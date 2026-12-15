@ KantoSilphCo_Elevator: generado por tools/kanto/convert.py a partir de SilphCo_Elevator_Frlg. No editar a mano.
KantoSilphCo_Elevator_MapScripts::
	.byte 0


KantoSilphCo_Elevator_EventScript_Panel::
	lockall
	message KantoSilphCo_Elevator_Text_Which
	waitmessage
	dynmultichoice 0, 0, FALSE, 6, 0, DYN_MULTICHOICE_CB_NONE, KantoSilphCo_Elevator_Text_Floor0, KantoSilphCo_Elevator_Text_Floor1, KantoSilphCo_Elevator_Text_Floor2, KantoSilphCo_Elevator_Text_Floor3, KantoSilphCo_Elevator_Text_Floor4, KantoSilphCo_Elevator_Text_Floor5, KantoSilphCo_Elevator_Text_Floor6, KantoSilphCo_Elevator_Text_Floor7, KantoSilphCo_Elevator_Text_Floor8, KantoSilphCo_Elevator_Text_Floor9, KantoSilphCo_Elevator_Text_Floor10
	goto_if_eq VAR_RESULT, 0, KantoSilphCo_Elevator_EventScript_Panel0
	goto_if_eq VAR_RESULT, 1, KantoSilphCo_Elevator_EventScript_Panel1
	goto_if_eq VAR_RESULT, 2, KantoSilphCo_Elevator_EventScript_Panel2
	goto_if_eq VAR_RESULT, 3, KantoSilphCo_Elevator_EventScript_Panel3
	goto_if_eq VAR_RESULT, 4, KantoSilphCo_Elevator_EventScript_Panel4
	goto_if_eq VAR_RESULT, 5, KantoSilphCo_Elevator_EventScript_Panel5
	goto_if_eq VAR_RESULT, 6, KantoSilphCo_Elevator_EventScript_Panel6
	goto_if_eq VAR_RESULT, 7, KantoSilphCo_Elevator_EventScript_Panel7
	goto_if_eq VAR_RESULT, 8, KantoSilphCo_Elevator_EventScript_Panel8
	goto_if_eq VAR_RESULT, 9, KantoSilphCo_Elevator_EventScript_Panel9
	goto_if_eq VAR_RESULT, 10, KantoSilphCo_Elevator_EventScript_Panel10
	closemessage
	releaseall
	end

KantoSilphCo_Elevator_EventScript_Panel0::
	setdynamicwarp MAP_KANTO_SILPH_CO_1F, 22, 3
	closemessage
	playse SE_ELEVATOR
	delay 60
	msgbox KantoSilphCo_Elevator_Text_Arrived0, MSGBOX_DEFAULT
	releaseall
	end

KantoSilphCo_Elevator_EventScript_Panel1::
	setdynamicwarp MAP_KANTO_SILPH_CO_2F, 22, 3
	closemessage
	playse SE_ELEVATOR
	delay 60
	msgbox KantoSilphCo_Elevator_Text_Arrived1, MSGBOX_DEFAULT
	releaseall
	end

KantoSilphCo_Elevator_EventScript_Panel2::
	setdynamicwarp MAP_KANTO_SILPH_CO_3F, 22, 3
	closemessage
	playse SE_ELEVATOR
	delay 60
	msgbox KantoSilphCo_Elevator_Text_Arrived2, MSGBOX_DEFAULT
	releaseall
	end

KantoSilphCo_Elevator_EventScript_Panel3::
	setdynamicwarp MAP_KANTO_SILPH_CO_4F, 22, 3
	closemessage
	playse SE_ELEVATOR
	delay 60
	msgbox KantoSilphCo_Elevator_Text_Arrived3, MSGBOX_DEFAULT
	releaseall
	end

KantoSilphCo_Elevator_EventScript_Panel4::
	setdynamicwarp MAP_KANTO_SILPH_CO_5F, 22, 3
	closemessage
	playse SE_ELEVATOR
	delay 60
	msgbox KantoSilphCo_Elevator_Text_Arrived4, MSGBOX_DEFAULT
	releaseall
	end

KantoSilphCo_Elevator_EventScript_Panel5::
	setdynamicwarp MAP_KANTO_SILPH_CO_6F, 20, 3
	closemessage
	playse SE_ELEVATOR
	delay 60
	msgbox KantoSilphCo_Elevator_Text_Arrived5, MSGBOX_DEFAULT
	releaseall
	end

KantoSilphCo_Elevator_EventScript_Panel6::
	setdynamicwarp MAP_KANTO_SILPH_CO_7F, 23, 3
	closemessage
	playse SE_ELEVATOR
	delay 60
	msgbox KantoSilphCo_Elevator_Text_Arrived6, MSGBOX_DEFAULT
	releaseall
	end

KantoSilphCo_Elevator_EventScript_Panel7::
	setdynamicwarp MAP_KANTO_SILPH_CO_8F, 22, 3
	closemessage
	playse SE_ELEVATOR
	delay 60
	msgbox KantoSilphCo_Elevator_Text_Arrived7, MSGBOX_DEFAULT
	releaseall
	end

KantoSilphCo_Elevator_EventScript_Panel8::
	setdynamicwarp MAP_KANTO_SILPH_CO_9F, 24, 3
	closemessage
	playse SE_ELEVATOR
	delay 60
	msgbox KantoSilphCo_Elevator_Text_Arrived8, MSGBOX_DEFAULT
	releaseall
	end

KantoSilphCo_Elevator_EventScript_Panel9::
	setdynamicwarp MAP_KANTO_SILPH_CO_10F, 13, 3
	closemessage
	playse SE_ELEVATOR
	delay 60
	msgbox KantoSilphCo_Elevator_Text_Arrived9, MSGBOX_DEFAULT
	releaseall
	end

KantoSilphCo_Elevator_EventScript_Panel10::
	setdynamicwarp MAP_KANTO_SILPH_CO_11F, 13, 3
	closemessage
	playse SE_ELEVATOR
	delay 60
	msgbox KantoSilphCo_Elevator_Text_Arrived10, MSGBOX_DEFAULT
	releaseall
	end

KantoSilphCo_Elevator_Text_Floor0:
	.string "PB$"

KantoSilphCo_Elevator_Text_Floor1:
	.string "P1$"

KantoSilphCo_Elevator_Text_Floor2:
	.string "P2$"

KantoSilphCo_Elevator_Text_Floor3:
	.string "P3$"

KantoSilphCo_Elevator_Text_Floor4:
	.string "P4$"

KantoSilphCo_Elevator_Text_Floor5:
	.string "P5$"

KantoSilphCo_Elevator_Text_Floor6:
	.string "P6$"

KantoSilphCo_Elevator_Text_Floor7:
	.string "P7$"

KantoSilphCo_Elevator_Text_Floor8:
	.string "P8$"

KantoSilphCo_Elevator_Text_Floor9:
	.string "P9$"

KantoSilphCo_Elevator_Text_Floor10:
	.string "P10$"



KantoSilphCo_Elevator_Text_Which:
	.string "¿A qué planta quieres ir?$"

KantoSilphCo_Elevator_Text_Arrived0:
	.string "Has llegado a la planta baja.$"

KantoSilphCo_Elevator_Text_Arrived1:
	.string "Has llegado a la planta 1.$"

KantoSilphCo_Elevator_Text_Arrived2:
	.string "Has llegado a la planta 2.$"

KantoSilphCo_Elevator_Text_Arrived3:
	.string "Has llegado a la planta 3.$"

KantoSilphCo_Elevator_Text_Arrived4:
	.string "Has llegado a la planta 4.$"

KantoSilphCo_Elevator_Text_Arrived5:
	.string "Has llegado a la planta 5.$"

KantoSilphCo_Elevator_Text_Arrived6:
	.string "Has llegado a la planta 6.$"

KantoSilphCo_Elevator_Text_Arrived7:
	.string "Has llegado a la planta 7.$"

KantoSilphCo_Elevator_Text_Arrived8:
	.string "Has llegado a la planta 8.$"

KantoSilphCo_Elevator_Text_Arrived9:
	.string "Has llegado a la planta 9.$"

KantoSilphCo_Elevator_Text_Arrived10:
	.string "Has llegado a la planta 10.$"

