@ KantoTrainerTower_Roof: generado por tools/kanto/convert.py a partir de TrainerTower_Roof_Frlg. No editar a mano.
KantoTrainerTower_Roof_MapScripts::
	.byte 0


KantoTrainerTower_Roof_EventScript_Owner::
	lock
	faceplayer
	msgbox KantoTrainerTower_Roof_Text_Owner, MSGBOX_DEFAULT
	goto_if_set FLAG_KANTO_TRAINER_TOWER_PRIZE, KantoTrainerTower_Roof_EventScript_OwnerDone
	msgbox KantoTrainerTower_Roof_Text_ThisIsForYou, MSGBOX_DEFAULT
	giveitem ITEM_ABILITY_PATCH
	goto_if_eq VAR_RESULT, FALSE, KantoTrainerTower_Roof_EventScript_OwnerFull
	setflag FLAG_KANTO_TRAINER_TOWER_PRIZE
KantoTrainerTower_Roof_EventScript_OwnerDone::
	msgbox KantoTrainerTower_Roof_Text_SeeYou, MSGBOX_DEFAULT
	release
	end

KantoTrainerTower_Roof_EventScript_OwnerFull::
	msgbox gText_TooBadBagIsFull, MSGBOX_DEFAULT
	release
	end


KantoTrainerTower_Roof_Text_Owner:
	.string "Hola.\p"
	.string "Soy el dueño de esta TORRE.\p"
	.string "La forma en que el cielo se extiende por\n"
	.string "encima de nosotros...\p"
	.string "La manera en que nos acaricia el\n"
	.string "viento...\p"
	.string "¡Es una maravilla!...\p"
	.string "Y la forma en que has luchado... es\n"
	.string "también espectacular...$"

KantoTrainerTower_Roof_Text_ThisIsForYou:
	.string "Esto es para ti...$"

KantoTrainerTower_Roof_Text_SeeYou:
	.string "Los ENTRENADORES de la TORRE vuelven a\n"
	.string "estar en forma cada día.\p"
	.string "Espero que no me defraudes.\p"
	.string "Nos vemos.$"

