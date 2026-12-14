#include "global.h"
#include "battle.h"
#include "battle_setup.h"
#include "trainer_pools.h"
#include "constants/abilities.h"
#include "constants/battle_ai.h"
#include "constants/items.h"
#include "constants/moves.h"
#include "constants/songs.h"
#include "constants/trainers.h"
#include "data.h"
#include "event_data.h"
#include "pokemon.h"
#include "rival_poler.h"
#include "test/overworld_script.h"
#include "test/test.h"

// En los tests gTrainers apunta a datos de prueba: cargamos los equipos reales.
static const struct Trainer sRealTrainers[DIFFICULTY_COUNT][TRAINERS_COUNT] =
{
#include "../src/data/trainers.h"
};

static void CreatePolerParty(struct Pokemon *party, u16 trainerId)
{
    CreateNPCTrainerPartyFromTrainer(party, &sRealTrainers[DIFFICULTY_NORMAL][trainerId]);
    Poler_ApplyRandomStats(party, trainerId);
}

static u32 SumEvs(struct Pokemon *mon)
{
    u32 stat, sum = 0;
    for (stat = 0; stat < NUM_STATS; stat++)
        sum += GetMonData(mon, MON_DATA_HP_EV + stat);
    return sum;
}

static struct Pokemon *FindFamily(struct Pokemon *party, u32 a, u32 b, u32 c)
{
    u32 i;
    for (i = 0; i < PARTY_SIZE; i++)
    {
        u32 species = GetMonData(&party[i], MON_DATA_SPECIES);
        if (species == a || species == b || species == c)
            return &party[i];
    }
    return NULL;
}

TEST("POLER: EVs totales crecen con cada combate y respetan los limites")
{
    static const u16 budgets[] = {48, 96, 144, 192, 256, 320, 384, 448, 480, 510};
    u32 trainerId = 0, i, stat;
    struct Pokemon party[PARTY_SIZE];

    for (i = TRAINER_POLER_FIRST; i <= TRAINER_POLER_LAST; i++)
        PARAMETRIZE { trainerId = i; }

    CreatePolerParty(party, trainerId);
    for (i = 0; i < PARTY_SIZE; i++)
    {
        if (GetMonData(&party[i], MON_DATA_SPECIES) == SPECIES_NONE)
            continue;
        EXPECT_EQ(SumEvs(&party[i]), budgets[trainerId - TRAINER_POLER_FIRST]);
        for (stat = 0; stat < NUM_STATS; stat++)
        {
            EXPECT_LE(GetMonData(&party[i], MON_DATA_HP_EV + stat), MAX_PER_STAT_EVS);
            EXPECT_LE(GetMonData(&party[i], MON_DATA_HP_IV + stat), MAX_PER_STAT_IVS);
        }
    }
}

TEST("POLER: el as es siempre de la linea de Beldum, shiny y evoluciona antes de tiempo")
{
    struct Pokemon party[PARTY_SIZE];
    struct Pokemon *ace;

    CreatePolerParty(party, TRAINER_POLER_RUSTBORO);
    ace = FindFamily(party, SPECIES_BELDUM, SPECIES_BELDUM, SPECIES_BELDUM);
    EXPECT(ace != NULL);
    EXPECT(IsMonShiny(ace));

    CreatePolerParty(party, TRAINER_POLER_DEWFORD);
    ace = FindFamily(party, SPECIES_METANG, SPECIES_METANG, SPECIES_METANG);
    EXPECT(ace != NULL);
    EXPECT(IsMonShiny(ace));
    EXPECT_LT(GetMonData(ace, MON_DATA_LEVEL), 20); // Metang normal: nivel 20

    CreatePolerParty(party, TRAINER_POLER_PETALBURG);
    ace = FindFamily(party, SPECIES_METAGROSS, SPECIES_METAGROSS, SPECIES_METAGROSS);
    EXPECT(ace != NULL);
    EXPECT(IsMonShiny(ace));
    EXPECT_LT(GetMonData(ace, MON_DATA_LEVEL), 45); // Metagross normal: nivel 45
}

TEST("POLER: IVs fijos en la misma partida, tambien tras evolucionar")
{
    struct Pokemon party1[PARTY_SIZE], party2[PARTY_SIZE];
    struct Pokemon *beldum, *metagross;
    u32 stat;
    bool32 allZero = TRUE;

    CreatePolerParty(party1, TRAINER_POLER_RUSTBORO);
    CreatePolerParty(party2, TRAINER_POLER_POSTGAME);
    beldum = FindFamily(party1, SPECIES_BELDUM, SPECIES_METANG, SPECIES_METAGROSS);
    metagross = FindFamily(party2, SPECIES_BELDUM, SPECIES_METANG, SPECIES_METAGROSS);
    EXPECT(beldum != NULL && metagross != NULL);
    for (stat = 0; stat < NUM_STATS; stat++)
    {
        EXPECT_EQ(GetMonData(beldum, MON_DATA_HP_IV + stat), GetMonData(metagross, MON_DATA_HP_IV + stat));
        if (GetMonData(beldum, MON_DATA_HP_IV + stat) != 0)
            allZero = FALSE;
    }
    EXPECT(!allZero);
}

TEST("POLER: otra partida (otro ID de entrenador) da otros IVs")
{
    struct Pokemon party1[PARTY_SIZE], party2[PARTY_SIZE];
    u32 stat;
    bool32 different = FALSE;

    gSaveBlock2Ptr->playerTrainerId[0] = 0x12;
    gSaveBlock2Ptr->playerTrainerId[1] = 0x34;
    CreatePolerParty(party1, TRAINER_POLER_RUSTBORO);
    gSaveBlock2Ptr->playerTrainerId[0] = 0xAB;
    gSaveBlock2Ptr->playerTrainerId[1] = 0xCD;
    CreatePolerParty(party2, TRAINER_POLER_RUSTBORO);
    for (stat = 0; stat < NUM_STATS; stat++)
    {
        if (GetMonData(&party1[2], MON_DATA_HP_IV + stat) != GetMonData(&party2[2], MON_DATA_HP_IV + stat))
            different = TRUE;
    }
    EXPECT(different);
}

TEST("POLER: los EVs crecientes suben las estadisticas")
{
    struct Pokemon party1[PARTY_SIZE], party2[PARTY_SIZE];
    // Mismo nivel y especie no se repiten entre combates, asi que se compara
    // un Swellow a nivel 47 (Arrecipolis) con el calculo sin EVs.
    struct Pokemon *swellow;
    u32 statsWithEvs, statsNoEvs, zero = 0, stat;

    CreatePolerParty(party1, TRAINER_POLER_SOOTOPOLIS);
    swellow = FindFamily(party1, SPECIES_SWELLOW, SPECIES_SWELLOW, SPECIES_SWELLOW);
    EXPECT(swellow != NULL);
    statsWithEvs = GetMonData(swellow, MON_DATA_ATK) + GetMonData(swellow, MON_DATA_DEF) + GetMonData(swellow, MON_DATA_SPEED)
                 + GetMonData(swellow, MON_DATA_SPATK) + GetMonData(swellow, MON_DATA_SPDEF) + GetMonData(swellow, MON_DATA_MAX_HP);
    memcpy(&party2[0], swellow, sizeof(struct Pokemon));
    for (stat = 0; stat < NUM_STATS; stat++)
        SetMonData(&party2[0], MON_DATA_HP_EV + stat, &zero);
    CalculateMonStats(&party2[0]);
    statsNoEvs = GetMonData(&party2[0], MON_DATA_ATK) + GetMonData(&party2[0], MON_DATA_DEF) + GetMonData(&party2[0], MON_DATA_SPEED)
               + GetMonData(&party2[0], MON_DATA_SPATK) + GetMonData(&party2[0], MON_DATA_SPDEF) + GetMonData(&party2[0], MON_DATA_MAX_HP);
    EXPECT_GT(statsWithEvs, statsNoEvs);
    EXPECT_EQ(GetMonData(swellow, MON_DATA_HP), GetMonData(swellow, MON_DATA_MAX_HP));
}

TEST("POLER: aparece en Algaria solo tras ganar la Liga y la Calle Victoria")
{
    u32 gameClear = 0, state = 0;
    PARAMETRIZE { gameClear = FALSE; state = 18; }
    PARAMETRIZE { gameClear = TRUE;  state = 16; }
    PARAMETRIZE { gameClear = TRUE;  state = 18; }
    PARAMETRIZE { gameClear = TRUE;  state = 20; }

    FlagSet(FLAG_HIDE_POLER_POSTGAME);
    if (gameClear)
        FlagSet(FLAG_SYS_GAME_CLEAR);
    else
        FlagClear(FLAG_SYS_GAME_CLEAR);
    VarSet(VAR_POLER_STATE, state);

    RUN_OVERWORLD_SCRIPT(
        call Poler_EventScript_MossdeepCheckPostgame;
    );
    EXPECT_EQ(FlagGet(FLAG_HIDE_POLER_POSTGAME), !(gameClear && state == 18));
}
