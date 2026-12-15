// Fase F: legendarios de otras generaciones en el postgame (ver tools/legendarios/generar.py).
#include "global.h"
#include "battle.h"
#include "event_data.h"
#include "legendarios.h"
#include "string_util.h"
#include "constants/battle.h"
#include "constants/flags.h"
#include "constants/vars.h"
#include "data/legendarios.h"

// VAR_0x8007: índice del legendario con el que se combate (lo pone el script).

// Se oculta antes del combate: al volver al mapa ya no aparece. Si huyes, el script lo vuelve a mostrar.
void Legendarios_AntesDelCombate(void)
{
    if (gSpecialVar_0x8007 < ARRAY_COUNT(sLegendariosFlags))
        FlagSet(sLegendariosFlags[gSpecialVar_0x8007]);
}

void Legendarios_DespuesDelCombate(void)
{
    u32 i = gSpecialVar_0x8007;
    if (i >= ARRAY_COUNT(sLegendariosFlags))
        return;
    switch (gSpecialVar_Result)
    {
    case B_OUTCOME_CAUGHT:
        VarSet(VAR_LEGENDARIOS_CAPTURADOS, VarGet(VAR_LEGENDARIOS_CAPTURADOS) | (1 << i));
        break;
    case B_OUTCOME_RAN:
    case B_OUTCOME_PLAYER_TELEPORTED:
        FlagClear(sLegendariosFlags[i]);
        break;
    }
}

// Al entrar en el Salón de la Fama vuelven todos los que no has capturado.
void Legendarios_TrasLaLiga(void)
{
    u32 capturados = VarGet(VAR_LEGENDARIOS_CAPTURADOS);
    for (u32 i = 0; i < ARRAY_COUNT(sLegendariosFlags); i++)
    {
        if (!(capturados & (1 << i)))
            FlagClear(sLegendariosFlags[i]);
    }
}

// INVESTIGADOR de Ciudad Colosalia. VAR_RESULT: legendario sin capturar del que dar pista, mejor uno que esté
// en su sitio (0xFFFF si no queda ninguno). VAR_0x8005: TRUE si ahora mismo no está (lo debilitaste).
// STR_VAR_1: cuántos quedan por capturar.
void Legendarios_BuscarPista(void)
{
    u32 capturados = VarGet(VAR_LEGENDARIOS_CAPTURADOS);
    u32 quedan = 0, ausente = 0xFFFF;
    gSpecialVar_Result = 0xFFFF;
    gSpecialVar_0x8005 = FALSE;
    for (u32 i = 0; i < ARRAY_COUNT(sLegendariosFlags); i++)
    {
        if (capturados & (1 << i))
            continue;
        quedan++;
        if (FlagGet(sLegendariosFlags[i]))
        {
            if (ausente == 0xFFFF)
                ausente = i;
        }
        else if (gSpecialVar_Result == 0xFFFF)
        {
            gSpecialVar_Result = i;
        }
    }
    if (gSpecialVar_Result == 0xFFFF && ausente != 0xFFFF)
    {
        gSpecialVar_Result = ausente;
        gSpecialVar_0x8005 = TRUE;
    }
    ConvertIntToDecimalStringN(gStringVar1, quedan, STR_CONV_MODE_LEFT_ALIGN, 2);
}
