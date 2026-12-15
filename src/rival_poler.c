#include "global.h"
#include "battle_setup.h"
#include "data.h"
#include "event_data.h"
#include "load_save.h"
#include "string_util.h"
#include "constants/characters.h"
#include "pokemon.h"
#include "rival_poler.h"
#include "constants/species.h"

// EVs totales por combate (Férrica ... Postgame). Máximo legal: 510.
static const u16 sEvBudget[TRAINER_POLER_LAST - TRAINER_POLER_FIRST + 1] =
{
    48,  // Ciudad Férrica
    96,  // Pueblo Azuliza
    144, // Ciudad Malvalona
    192, // Pueblo Lavacalda
    256, // Ciudad Petalia
    320, // Ciudad Arborada
    384, // Ciudad Algaria
    448, // Arrecípolis
    480, // Calle Victoria
    510, // Postgame (Ciudad Algaria)
};

// Generador propio (xorshift32) para no alterar el RNG global del juego.
static u32 NextRand(u32 *state)
{
    u32 x = *state;
    x ^= x << 13;
    x ^= x >> 17;
    x ^= x << 5;
    *state = x;
    return x;
}

static u32 GetFirstEvolutionStage(u32 species)
{
    u32 pre;
    u32 guard = 0;
    while ((pre = GetSpeciesPreEvolution(species)) != SPECIES_NONE && guard++ < 4)
        species = pre;
    return species;
}

void Poler_ApplyRandomStats(struct Pokemon *party, u16 trainerNum)
{
    u32 i, stat;
    u32 otId = READ_OTID_FROM_SAVE;
    u32 budget = sEvBudget[trainerNum - TRAINER_POLER_FIRST];

    for (i = 0; i < PARTY_SIZE; i++)
    {
        struct Pokemon *mon = &party[i];
        u32 species = GetMonData(mon, MON_DATA_SPECIES);
        u32 state, weights[NUM_STATS], weightSum = 0, given = 0;
        u8 evs[NUM_STATS], value;

        if (species == SPECIES_NONE)
            continue;

        state = otId ^ (GetFirstEvolutionStage(species) * 0x9E3779B1u);
        if (state == 0)
            state = 0x1234567;
        // Descartar las primeras salidas para mezclar mejor la semilla
        for (stat = 0; stat < 4; stat++)
            NextRand(&state);

        // IVs: 0-31 en cada estadística
        for (stat = 0; stat < NUM_STATS; stat++)
        {
            value = NextRand(&state) % (MAX_PER_STAT_IVS + 1);
            SetMonData(mon, MON_DATA_HP_IV + stat, &value);
        }

        // EVs: pesos aleatorios fijos por partida, escalados al total del combate
        for (stat = 0; stat < NUM_STATS; stat++)
        {
            weights[stat] = 1 + NextRand(&state) % 100;
            weightSum += weights[stat];
        }
        for (stat = 0; stat < NUM_STATS; stat++)
        {
            u32 ev = budget * weights[stat] / weightSum;
            if (ev > MAX_PER_STAT_EVS)
                ev = MAX_PER_STAT_EVS;
            evs[stat] = ev;
            given += ev;
        }
        // Repartir el sobrante (redondeos o topes de 252) en orden aleatorio
        stat = NextRand(&state) % NUM_STATS;
        while (given < budget)
        {
            u32 tries;
            for (tries = 0; tries < NUM_STATS && evs[stat] >= MAX_PER_STAT_EVS; tries++)
                stat = (stat + 1) % NUM_STATS;
            if (tries == NUM_STATS)
                break;
            evs[stat]++;
            given++;
            stat = (stat + 1) % NUM_STATS;
        }
        for (stat = 0; stat < NUM_STATS; stat++)
            SetMonData(mon, MON_DATA_HP_EV + stat, &evs[stat]);

        CalculateMonStats(mon);
    }
}

// ---------------------------------------------------------------------------
// Combate de exhibición POLER contra ADRIAN (Ciudad Algaria, postgame)
// ---------------------------------------------------------------------------

bool32 IsExhibitionBattle(void)
{
    return VarGet(VAR_EXHIBICION) != 0;
}

// Nombre del jugador mientras dura la exhibición (los mensajes dicen "POLER usó…")
static EWRAM_DATA u8 sNombreJugador[PLAYER_NAME_LENGTH + 1] = {0};

void Exhibicion_Preparar(void)
{
    u32 trainerId = (gSpecialVar_0x8004 == 0) ? TRAINER_POLER_EXHIBICION : TRAINER_ADRIAN_EXHIBICION;

    SavePlayerParty();
    ZeroPlayerPartyMons();
    CreateNPCTrainerPartyFromTrainer(gParties[B_TRAINER_PLAYER], GetTrainerStructFromId(trainerId));
    if (trainerId == TRAINER_POLER_EXHIBICION)
        Poler_ApplyRandomStats(gParties[B_TRAINER_PLAYER], TRAINER_POLER_POSTGAME);
    CalculatePlayerPartyCount();
    StringCopy(sNombreJugador, gSaveBlock2Ptr->playerName);
    StringCopyN(gSaveBlock2Ptr->playerName, (trainerId == TRAINER_POLER_EXHIBICION) ? COMPOUND_STRING("POLER") : COMPOUND_STRING("ADRIAN"), PLAYER_NAME_LENGTH);
    gSaveBlock2Ptr->playerName[PLAYER_NAME_LENGTH] = EOS;
    // 1 = juegas como POLER, 2 = como ADRIAN (elige el sprite de espaldas; ver GetPlayerTrainerPic)
    VarSet(VAR_EXHIBICION, (trainerId == TRAINER_POLER_EXHIBICION) ? 1 : 2);
}

void Exhibicion_Restaurar(void)
{
    LoadPlayerParty();
    CalculatePlayerPartyCount();
    if (sNombreJugador[0] != EOS && sNombreJugador[0] != 0)
        StringCopy(gSaveBlock2Ptr->playerName, sNombreJugador);
    VarSet(VAR_EXHIBICION, 0);
}
