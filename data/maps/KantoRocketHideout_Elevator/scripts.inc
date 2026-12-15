@ KantoRocketHideout_Elevator: generado por tools/kanto/convert.py a partir de RocketHideout_Elevator_Frlg. No editar a mano.
KantoRocketHideout_Elevator_MapScripts::
	.byte 0


KantoRocketHideout_Elevator_EventScript_Panel::
	lockall
	message KantoRocketHideout_Elevator_Text_Which
	waitmessage
	dynmultichoice 0, 0, FALSE, 6, 0, DYN_MULTICHOICE_CB_NONE, KantoRocketHideout_Elevator_Text_Floor0, KantoRocketHideout_Elevator_Text_Floor1, KantoRocketHideout_Elevator_Text_Floor2
	goto_if_eq VAR_RESULT, 0, KantoRocketHideout_Elevator_EventScript_Panel0
	goto_if_eq VAR_RESULT, 1, KantoRocketHideout_Elevator_EventScript_Panel1
	goto_if_eq VAR_RESULT, 2, KantoRocketHideout_Elevator_EventScript_Panel2
	closemessage
	releaseall
	end

KantoRocketHideout_Elevator_EventScript_Panel0::
	setdynamicwarp MAP_KANTO_ROCKET_HIDEOUT_B1F, 24, 25
	closemessage
	playse SE_ELEVATOR
	delay 60
	msgbox KantoRocketHideout_Elevator_Text_Arrived0, MSGBOX_DEFAULT
	releaseall
	end

KantoRocketHideout_Elevator_EventScript_Panel1::
	setdynamicwarp MAP_KANTO_ROCKET_HIDEOUT_B2F, 28, 16
	closemessage
	playse SE_ELEVATOR
	delay 60
	msgbox KantoRocketHideout_Elevator_Text_Arrived1, MSGBOX_DEFAULT
	releaseall
	end

KantoRocketHideout_Elevator_EventScript_Panel2::
	setdynamicwarp MAP_KANTO_ROCKET_HIDEOUT_B4F, 20, 23
	closemessage
	playse SE_ELEVATOR
	delay 60
	msgbox KantoRocketHideout_Elevator_Text_Arrived2, MSGBOX_DEFAULT
	releaseall
	end

KantoRocketHideout_Elevator_Text_Floor0:
	.string "S1$"

KantoRocketHideout_Elevator_Text_Floor1:
	.string "S2$"

KantoRocketHideout_Elevator_Text_Floor2:
	.string "S4$"



KantoRocketHideout_Elevator_Text_Which:
	.string "¿A qué planta quieres ir?$"

KantoRocketHideout_Elevator_Text_Arrived0:
	.string "Has llegado a el sótano 1.$"

KantoRocketHideout_Elevator_Text_Arrived1:
	.string "Has llegado a el sótano 2.$"

KantoRocketHideout_Elevator_Text_Arrived2:
	.string "Has llegado a el sótano 4.$"

