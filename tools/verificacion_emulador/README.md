# Verificación con emulador (sin pantalla)

Herramientas para comprobar mapas y escenas sin jugar a mano.

- `run.c`: ejecuta la ROM con libmgba siguiendo un guion de teclas y guarda capturas PNG.
  Compilar: `sudo apt install libmgba-dev libpng-dev && gcc -O2 -o run run.c -lmgba -lpng`
- `mkverify.sh MAPA X Y`: crea `verify.gba`, una build temporal en la que "NUEVA PARTIDA"
  salta la intro y aparece directamente en `MAPA` (x, y), con texto rápido y la Liga ya ganada.
  Lleva un MEWTWO de nivel 100 para probar combates. Restaura los archivos al terminar. **No usar esa ROM para jugar.**
  Opcional: `mkverify.sh MAPA X Y MOVE_X` cambia su primer movimiento, y la variable `EXTRA` añade código C
  al empezar (p. ej. `EXTRA='FlagSet(FLAG_KANTO_DEFEATED_LORELEI)'`).

Formato del guion (una orden por línea):

```
400 -            # esperar 400 frames
6 UP             # mantener ARRIBA 6 frames (A, B, START, SELECT, UP, DOWN, LEFT, RIGHT, R, L; combinables con +)
300 START*       # el * pulsa a toques (2 de cada 8 frames), útil para pasar textos
shot foto.png    # guardar captura
```

Ejemplo: `./mkverify.sh MAP_LILYCOVE_CITY_HARBOR 14 12 && ./run verify.gba ejemplo_barco_kanto.txt`
