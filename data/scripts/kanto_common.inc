@ Scripts comunes de Kanto (postgame).

@ Obrero que corta el paso hacia zonas de Kanto que aún no están abiertas.
KantoCommon_EventScript_RoadClosedWorker::
	msgbox KantoCommon_Text_RoadClosed, MSGBOX_NPC
	end

KantoCommon_EventScript_RoadClosedStepRight::
	lockall
	msgbox KantoCommon_Text_RoadClosed, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, KantoCommon_Movement_StepRight
	waitmovement 0
	releaseall
	end

KantoCommon_EventScript_RoadClosedStepLeft::
	lockall
	msgbox KantoCommon_Text_RoadClosed, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, KantoCommon_Movement_StepLeft
	waitmovement 0
	releaseall
	end

KantoCommon_EventScript_RoadClosedStepDown::
	lockall
	msgbox KantoCommon_Text_RoadClosed, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, KantoCommon_Movement_StepDown
	waitmovement 0
	releaseall
	end

KantoCommon_Movement_StepRight:
	walk_right
	step_end

KantoCommon_Movement_StepLeft:
	walk_left
	step_end

KantoCommon_Movement_StepDown:
	walk_down
	step_end

KantoCommon_Text_RoadClosed:
	.string "OBRERO: ¡Alto ahí!\p"
	.string "Estamos de obras en este camino.\n"
	.string "Vuelve más adelante, ¿vale?$"
