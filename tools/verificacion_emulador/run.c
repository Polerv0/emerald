// Ejecuta una ROM de GBA sin pantalla siguiendo un guion de teclas y guarda capturas PNG.
#include <mgba/core/core.h>
#include <mgba/core/log.h>
#include <mgba/core/config.h>
#include <mgba-util/vfs.h>
#include <png.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static void nolog(struct mLogger *l, int c, enum mLogLevel lv, const char *f, va_list a) { (void)l;(void)c;(void)lv;(void)f;(void)a; }
static struct mLogger sLogger = { .log = nolog };

static void save_png(const char *path, const uint32_t *buf, unsigned w, unsigned h) {
    FILE *fp = fopen(path, "wb");
    png_structp p = png_create_write_struct(PNG_LIBPNG_VER_STRING, NULL, NULL, NULL);
    png_infop info = png_create_info_struct(p);
    png_init_io(p, fp);
    png_set_IHDR(p, info, w, h, 8, PNG_COLOR_TYPE_RGB, PNG_INTERLACE_NONE, PNG_COMPRESSION_TYPE_DEFAULT, PNG_FILTER_TYPE_DEFAULT);
    png_write_info(p, info);
    unsigned char *row = malloc(w * 3);
    for (unsigned y = 0; y < h; y++) {
        for (unsigned x = 0; x < w; x++) {
            uint32_t c = buf[y * w + x];
            row[x*3] = c & 0xFF; row[x*3+1] = (c >> 8) & 0xFF; row[x*3+2] = (c >> 16) & 0xFF;
        }
        png_write_row(p, row);
    }
    png_write_end(p, NULL); png_destroy_write_struct(&p, &info); fclose(fp); free(row);
}

static int parse_keys(const char *s) {
    static const char *names[] = {"A","B","SELECT","START","RIGHT","LEFT","UP","DOWN","R","L"};
    char tmp[64]; strncpy(tmp, s, 63); tmp[63] = 0;
    int k = 0;
    for (char *t = strtok(tmp, "+*"); t; t = strtok(NULL, "+*"))
        for (int i = 0; i < 10; i++) if (!strcmp(t, names[i])) k |= 1 << i;
    return k;
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "uso: run rom.gba guion.txt\n"); return 1; }
    mLogSetDefaultLogger(&sLogger);
    struct mCore *core = mCoreFind(argv[1]);
    core->init(core);
    mCoreInitConfig(core, NULL);
    unsigned w, h; core->desiredVideoDimensions(core, &w, &h);
    uint32_t *buf = calloc(w * h, 4);
    core->setVideoBuffer(core, (void *)buf, w);
    if (!mCoreLoadFile(core, argv[1])) { fprintf(stderr, "no carga\n"); return 1; }
    core->reset(core);
    FILE *f = fopen(argv[2], "r"); char line[256]; long total = 0;
    while (fgets(line, sizeof line, f)) {
        char a[64] = "", b[64] = "";
        if (sscanf(line, "%63s %63s", a, b) < 1 || a[0] == '#') continue;
        if (!strcmp(a, "shot")) { save_png(b, buf, w, h); printf("captura %s (frame %ld)\n", b, total); continue; }
        int n = atoi(a); int keys = parse_keys(b[0] ? b : "-");
        for (int i = 0; i < n; i++) {
            // pulsaciones: mantiene la tecla 2 frames de cada 8 para que cuenten como toques en menús
            int k = keys;
            if (strchr(b, '*') && (i % 8) >= 2) k = 0;
            core->setKeys(core, k); core->runFrame(core); total++;
        }
    }
    return 0;
}
