@ KantoTwoIsland_House: generado por tools/kanto/convert.py a partir de TwoIsland_House_Frlg. No editar a mano.
KantoTwoIsland_House_MapScripts::
	.byte 0


KantoTwoIsland_House_EventScript_MoveManiac::
	lockall
	faceplayer
	msgbox KantoTwoIsland_House_Text_Intro, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, KantoTwoIsland_House_EventScript_MoveManiacBye
KantoTwoIsland_House_EventScript_MoveManiacChooseMon::
	msgbox KantoTwoIsland_House_Text_WhichMon, MSGBOX_DEFAULT
	setmoverelearnerstate MOVE_RELEARNER_LEVEL_UP_MOVES
	chooseboxmon SELECT_PC_MON_MOVE_RELEARNER
	waitstate
	goto_if_eq VAR_0x8004, PARTY_SLOT_CANCEL, KantoTwoIsland_House_EventScript_MoveManiacBye
	special IsSelectedMonEgg
	goto_if_eq VAR_RESULT, TRUE, KantoTwoIsland_House_EventScript_MoveManiacEgg
	special Special_HasMoveToRelearn
	goto_if_eq VAR_RESULT, FALSE, KantoTwoIsland_House_EventScript_MoveManiacNoMove
	msgbox KantoTwoIsland_House_Text_WhichMove, MSGBOX_DEFAULT
	special TeachMoveRelearnerMove
	goto_if_eq VAR_RESULT, FALSE, KantoTwoIsland_House_EventScript_MoveManiacChooseMon
	goto KantoTwoIsland_House_EventScript_MoveManiacBye
	end

KantoTwoIsland_House_EventScript_MoveManiacEgg::
	msgbox KantoTwoIsland_House_Text_Egg, MSGBOX_DEFAULT
	goto KantoTwoIsland_House_EventScript_MoveManiacChooseMon
	end

KantoTwoIsland_House_EventScript_MoveManiacNoMove::
	msgbox KantoTwoIsland_House_Text_NoMove, MSGBOX_DEFAULT
	goto KantoTwoIsland_House_EventScript_MoveManiacChooseMon
	end

KantoTwoIsland_House_EventScript_MoveManiacBye::
	msgbox KantoTwoIsland_House_Text_Bye, MSGBOX_DEFAULT
	releaseall
	end


KantoTwoIsland_House_Text_Intro:
	.string "Soy el TUTOR de MOVIMIENTOS.\p"
	.string "Me sé todos los movimientos que\n"
	.string "aprenden los POKéMON. Todos, toditos,\l"
	.string "todos. Y puedo enseñar.\p"
	.string "A un CAMPEÓN no le cobro ni una SETA.\n"
	.string "¿Quieres que le enseñe un movimiento a\l"
	.string "uno de tus POKéMON?$"

KantoTwoIsland_House_Text_WhichMon:
	.string "¿A qué POKéMON le enseño un\n"
	.string "movimiento?$"

KantoTwoIsland_House_Text_WhichMove:
	.string "¿Qué movimiento quieres que aprenda?$"

KantoTwoIsland_House_Text_Egg:
	.string "¡Pero si es un HUEVO! No le puedo\n"
	.string "enseñar nada.$"

KantoTwoIsland_House_Text_NoMove:
	.string "No hay ningún movimiento que pueda\n"
	.string "enseñarle a ese POKéMON.$"

KantoTwoIsland_House_Text_Bye:
	.string "Vuelve cuando quieras. Me sé todos los\n"
	.string "movimientos.$"

