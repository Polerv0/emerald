#!/bin/bash
# Build temporal: la partida nueva empieza directamente en el mapa indicado ($1 x y)
set -e
cd "$(dirname "$0")/../.."
MAP=${1:-MAP_KANTO_PALLET_TOWN}; X=${2:-11}; Y=${3:-18}; MOVE=${4:-MOVE_PSYSTRIKE}
sed -i 's/            gTasks\[taskId\].func = Task_NewGameBirchSpeech_Init;/            SetMainCallback2(CB2_NewGame); DestroyTask(taskId); return; \/\/ VERIFY_KANTO/' src/main_menu.c
sed -i "s/SetWarpDestination(MAP_GROUP(MAP_INSIDE_OF_TRUCK), MAP_NUM(MAP_INSIDE_OF_TRUCK), WARP_ID_NONE, -1, -1);/SetWarpDestination(MAP_GROUP($MAP), MAP_NUM($MAP), WARP_ID_NONE, $X, $Y); FlagSet(FLAG_SYS_GAME_CLEAR); FlagSet(FLAG_BADGE08_GET); ${EXTRA:-}; ScriptGiveMon(SPECIES_MEWTWO, 100, ITEM_NONE); { u16 vm = $MOVE; u8 vp = 99; SetMonData(\\&gPlayerParty[0], MON_DATA_MOVE1, \\&vm); SetMonData(\\&gPlayerParty[0], MON_DATA_PP1, \\&vp); } \/\/ VERIFY_KANTO/" src/new_game.c
sed -i "s/optionsTextSpeed = OPTIONS_TEXT_SPEED_MID;/optionsTextSpeed = OPTIONS_TEXT_SPEED_FAST; gSaveBlock2Ptr->playerName[0] = 0xCA; gSaveBlock2Ptr->playerName[1] = 0xCC; gSaveBlock2Ptr->playerName[2] = 0xBF; gSaveBlock2Ptr->playerName[3] = EOS; \/\/ VERIFY_KANTO/" src/new_game.c
sed -i 's/^#include "global.h"$/#include "global.h"\n#include "script_pokemon_util.h" \/\/ VERIFY_KANTO/' src/new_game.c
make -j8 > tools/verificacion_emulador/build_verificacion.log 2>&1 || { git checkout src/main_menu.c src/new_game.c; echo FALLO; exit 1; }
cp pokeemerald.gba tools/verificacion_emulador/verify.gba
git checkout -q src/main_menu.c src/new_game.c
# vuelve a compilar la ROM normal para no dejar la de prueba como pokeemerald.gba
make -j8 >> tools/verificacion_emulador/build_verificacion.log 2>&1
echo listo
