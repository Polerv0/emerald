#ifndef GUARD_RIVAL_POLER_H
#define GUARD_RIVAL_POLER_H

#include "constants/opponents.h"

#define IS_POLER_TRAINER(id) ((id) >= TRAINER_POLER_FIRST && (id) <= TRAINER_POLER_LAST)

// Sustituye los IVs y EVs del equipo de POLER:
// - IVs: aleatorios, pero fijos para cada partida (dependen del ID del jugador
//   y de la familia evolutiva, así su Metagross tiene los mismos IVs que su Beldum).
// - EVs: reparto aleatorio fijo por partida; el total crece con cada combate.
void Poler_ApplyRandomStats(struct Pokemon *party, u16 trainerNum);

#endif // GUARD_RIVAL_POLER_H
