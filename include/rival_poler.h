#ifndef GUARD_RIVAL_POLER_H
#define GUARD_RIVAL_POLER_H

#include "constants/opponents.h"

#define IS_POLER_TRAINER(id) ((id) >= TRAINER_POLER_FIRST && (id) <= TRAINER_POLER_LAST)

// Sustituye los IVs y EVs del equipo de POLER:
// - IVs: aleatorios, pero fijos para cada partida (dependen del ID del jugador
//   y de la familia evolutiva, así su Metagross tiene los mismos IVs que su Beldum).
// - EVs: reparto aleatorio fijo por partida; el total crece con cada combate.
void Poler_ApplyRandomStats(struct Pokemon *party, u16 trainerNum);

// Combate de exhibición POLER contra ADRIAN: el jugador lleva a uno de los dos.
// Exhibicion_Preparar (special): VAR_0x8004 = 0 para llevar a POLER, 1 para ADRIAN.
// Guarda el equipo del jugador y lo sustituye por el elegido.
// Exhibicion_Restaurar (special): devuelve el equipo del jugador.
void Exhibicion_Preparar(void);
void Exhibicion_Restaurar(void);
bool32 IsExhibitionBattle(void);

#endif // GUARD_RIVAL_POLER_H
