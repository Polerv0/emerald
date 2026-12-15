@ KantoOneIsland_TreasureBeach: generado por tools/kanto/convert.py a partir de OneIsland_TreasureBeach_Frlg. No editar a mano.
KantoOneIsland_TreasureBeach_MapScripts::
	.byte 0

KantoOneIsland_TreasureBeach_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_AMARA, KantoOneIsland_TreasureBeach_Text_Obj0_Intro, KantoOneIsland_TreasureBeach_Text_Obj0_Defeat
	msgbox KantoOneIsland_TreasureBeach_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoOneIsland_TreasureBeach_EventScript_Obj1::
	msgbox KantoOneIsland_TreasureBeach_Text_Obj1, MSGBOX_NPC
	end



KantoOneIsland_TreasureBeach_Text_Obj0_Intro:
	.string "¡Me encanta quedarme flotando y notar\n"
	.string "el movimiento de las olas!$"

KantoOneIsland_TreasureBeach_Text_Obj0_Defeat:
	.string "¡He perdido! ¡Eso ya no me gusta nada!$"

KantoOneIsland_TreasureBeach_Text_Obj0_After:
	.string "El mar tiene una temperatura increíble\n"
	.string "en esta zona.$"

KantoOneIsland_TreasureBeach_Text_Obj1:
	.string "Muchas veces la marea trae objetos de\n"
	.string "gran valor a la playa.\p"
	.string "Por eso vengo con frecuencia a peinar\n"
	.string "la arena.$"

