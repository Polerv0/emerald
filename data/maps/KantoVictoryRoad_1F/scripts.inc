@ KantoVictoryRoad_1F: generado por tools/kanto/convert.py a partir de VictoryRoad_1F_Frlg. No editar a mano.
KantoVictoryRoad_1F_MapScripts::
	.byte 0

KantoVictoryRoad_1F_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_ROLANDO, KantoVictoryRoad_1F_Text_Obj0_Intro, KantoVictoryRoad_1F_Text_Obj0_Defeat
	msgbox KantoVictoryRoad_1F_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoVictoryRoad_1F_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_NAOMI, KantoVictoryRoad_1F_Text_Obj1_Intro, KantoVictoryRoad_1F_Text_Obj1_Defeat
	msgbox KantoVictoryRoad_1F_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoVictoryRoad_1F_EventScript_Obj2::
	finditem ITEM_RARE_CANDY
	end

KantoVictoryRoad_1F_EventScript_Obj3::
	finditem ITEM_MAX_ELIXIR
	end



KantoVictoryRoad_1F_Text_Obj0_Intro:
	.string "¡Aquí solo llegan los mejores\n"
	.string "entrenadores de KANTO!$"

KantoVictoryRoad_1F_Text_Obj0_Defeat:
	.string "¡Eres de otro nivel!$"

KantoVictoryRoad_1F_Text_Obj0_After:
	.string "La salida está más arriba.$"

KantoVictoryRoad_1F_Text_Obj1_Intro:
	.string "¡Llevo meses entrenando en esta cueva!$"

KantoVictoryRoad_1F_Text_Obj1_Defeat:
	.string "¡Meses perdidos!$"

KantoVictoryRoad_1F_Text_Obj1_After:
	.string "Tú sí que estás preparado para la LIGA.$"

