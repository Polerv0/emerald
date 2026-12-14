#include "global.h"
#include "battle.h"
#include "battle_setup.h"
#include "trainer_pools.h"
#include "constants/abilities.h"
#include "constants/battle_ai.h"
#include "constants/form_change_types.h"
#include "constants/items.h"
#include "constants/moves.h"
#include "constants/songs.h"
#include "constants/trainers.h"
#include "data.h"
#include "item.h"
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

// Fase D: equipos rehechos de lideres, jefes, Alto Mando y Campeon.
static const u16 sReworkedTrainers[] =
{
    TRAINER_ROXANNE_1, TRAINER_BRAWLY_1, TRAINER_WATTSON_1, TRAINER_FLANNERY_1,
    TRAINER_NORMAN_1, TRAINER_WINONA_1, TRAINER_TATE_AND_LIZA_1, TRAINER_JUAN_1,
    TRAINER_MAXIE_MT_CHIMNEY, TRAINER_MAXIE_MAGMA_HIDEOUT, TRAINER_MAXIE_MOSSDEEP, TRAINER_ARCHIE,
    TRAINER_SIDNEY, TRAINER_PHOEBE, TRAINER_GLACIA, TRAINER_DRAKE, TRAINER_WALLACE, TRAINER_STEVEN,
    TRAINER_POLER_RUSTBORO, TRAINER_POLER_DEWFORD, TRAINER_POLER_MAUVILLE, TRAINER_POLER_LAVARIDGE,
    TRAINER_POLER_PETALBURG, TRAINER_POLER_FORTREE, TRAINER_POLER_MOSSDEEP, TRAINER_POLER_SOOTOPOLIS,
    TRAINER_POLER_VICTORY_ROAD, TRAINER_POLER_POSTGAME, TRAINER_ADRIAN,
    TRAINER_KANTO_RICK, TRAINER_KANTO_DOUG, TRAINER_KANTO_SAMMY, TRAINER_KANTO_ANTHONY,
    TRAINER_KANTO_CHARLIE, TRAINER_KANTO_LIAM, TRAINER_KANTO_BROCK, TRAINER_KANTO_MISTY, TRAINER_KANTO_LT_SURGE, TRAINER_KANTO_SABRINA, TRAINER_KANTO_ERIKA, TRAINER_KANTO_KOGA, TRAINER_KANTO_BLAINE, TRAINER_KANTO_GIOVANNI, TRAINER_KANTO_LORELEI, TRAINER_KANTO_BRUNO, TRAINER_KANTO_AGATHA, TRAINER_KANTO_LANCE,
};

TEST("Fase D: habilidades validas, 4 movimientos y una sola megapiedra por equipo")
{
    u32 t, i, j;
    for (t = 0; t < ARRAY_COUNT(sReworkedTrainers); t++)
    {
        const struct Trainer *trainer = &sRealTrainers[DIFFICULTY_NORMAL][sReworkedTrainers[t]];
        u32 megas = 0;
        for (i = 0; i < trainer->partySize; i++)
        {
            const struct TrainerMon *mon = &trainer->party[i];
            bool32 found = (mon->ability == ABILITY_NONE);
            for (j = 0; j < NUM_ABILITY_SLOTS; j++)
                if (gSpeciesInfo[mon->species].abilities[j] == mon->ability)
                    found = TRUE;
            if (!found)
                Test_ExitWithResult(TEST_RESULT_FAIL, __LINE__, ":Lentrenador %d, pokemon %d: habilidad %d no valida", sReworkedTrainers[t], i, mon->ability);
            for (j = 0; j < MAX_MON_MOVES; j++)
                EXPECT_NE(mon->moves[j], MOVE_NONE);
            if (GetItemHoldEffect(mon->heldItem) == HOLD_EFFECT_MEGA_STONE)
            {
                const struct FormChange *fc = GetSpeciesFormChanges(mon->species);
                bool32 matches = FALSE;
                megas++;
                for (j = 0; fc != NULL && fc[j].method != FORM_CHANGE_TERMINATOR; j++)
                    if (fc[j].method == FORM_CHANGE_BATTLE_MEGA_EVOLUTION_ITEM && fc[j].param1 == mon->heldItem)
                        matches = TRUE;
                EXPECT(matches);
            }
        }
        EXPECT_LE(megas, 1);
    }
}

TEST("POLER: solo usa Dynamax en el combate final, con Gyarados y sin megapiedra")
{
    u32 trainerId = 0, i, dynamaxers = 0;
    struct Pokemon party[PARTY_SIZE];

    for (i = TRAINER_POLER_FIRST; i <= TRAINER_POLER_LAST; i++)
        PARAMETRIZE { trainerId = i; }

    CreatePolerParty(party, trainerId);
    for (i = 0; i < PARTY_SIZE; i++)
    {
        if (GetMonData(&party[i], MON_DATA_SPECIES) == SPECIES_NONE)
            continue;
        if (GetMonData(&party[i], MON_DATA_DYNAMAX_LEVEL) == BLOCK_AI_DYNAMAX)
            continue;
        dynamaxers++;
        EXPECT_EQ(trainerId, TRAINER_POLER_POSTGAME);
        EXPECT_EQ(GetMonData(&party[i], MON_DATA_SPECIES), SPECIES_GYARADOS);
        EXPECT_NE(GetItemHoldEffect(GetMonData(&party[i], MON_DATA_HELD_ITEM)), HOLD_EFFECT_MEGA_STONE);
    }
    EXPECT_EQ(dynamaxers, trainerId == TRAINER_POLER_POSTGAME ? 1 : 0);
}
