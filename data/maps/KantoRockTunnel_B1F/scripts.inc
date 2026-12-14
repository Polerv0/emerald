@ KantoRockTunnel_B1F: generado por tools/kanto/convert.py a partir de RockTunnel_B1F_Frlg. No editar a mano.
KantoRockTunnel_B1F_MapScripts::
	.byte 0

KantoRockTunnel_B1F_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_DUDLEY, KantoRockTunnel_B1F_Text_Obj1_Intro, KantoRockTunnel_B1F_Text_Obj1_Defeat
	msgbox KantoRockTunnel_B1F_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoRockTunnel_B1F_EventScript_Obj3::
	trainerbattle_single TRAINER_KANTO_ALLEN, KantoRockTunnel_B1F_Text_Obj3_Intro, KantoRockTunnel_B1F_Text_Obj3_Defeat
	msgbox KantoRockTunnel_B1F_Text_Obj3_After, MSGBOX_AUTOCLOSE
	end

KantoRockTunnel_B1F_EventScript_Obj5::
	trainerbattle_single TRAINER_KANTO_STEVE, KantoRockTunnel_B1F_Text_Obj5_Intro, KantoRockTunnel_B1F_Text_Obj5_Defeat
	msgbox KantoRockTunnel_B1F_Text_Obj5_After, MSGBOX_AUTOCLOSE
	end

KantoRockTunnel_B1F_EventScript_Obj6::
	trainerbattle_single TRAINER_KANTO_MARTHA, KantoRockTunnel_B1F_Text_Obj6_Intro, KantoRockTunnel_B1F_Text_Obj6_Defeat
	msgbox KantoRockTunnel_B1F_Text_Obj6_After, MSGBOX_AUTOCLOSE
	end

KantoRockTunnel_B1F_EventScript_Obj9::
	finditem ITEM_MAX_REVIVE
	end

KantoRockTunnel_B1F_EventScript_Obj10::
	finditem ITEM_MAX_ETHER
	end



KantoRockTunnel_B1F_Text_Obj1_Intro:
	.string "¡Aquí abajo no llega ni la luz! ¡Ni tú!$"

KantoRockTunnel_B1F_Text_Obj1_Defeat:
	.string "¡Me has deslumbrado!$"

KantoRockTunnel_B1F_Text_Obj1_After:
	.string "Sube por las escaleras para salir.$"

KantoRockTunnel_B1F_Text_Obj3_Intro:
	.string "¡Un solo POKéMON me basta para ganarte!$"

KantoRockTunnel_B1F_Text_Obj3_Defeat:
	.string "¡No me bastaba!$"

KantoRockTunnel_B1F_Text_Obj3_After:
	.string "Tendré que capturar más.$"

KantoRockTunnel_B1F_Text_Obj5_Intro:
	.string "¡Mis POKéMON son de colección!$"

KantoRockTunnel_B1F_Text_Obj5_Defeat:
	.string "¡Mi colección!$"

KantoRockTunnel_B1F_Text_Obj5_After:
	.string "Algún día tendré todos los POKéMON.$"

KantoRockTunnel_B1F_Text_Obj6_Intro:
	.string "¡Uf, qué oscuro! ¡Un combate me animará!$"

KantoRockTunnel_B1F_Text_Obj6_Defeat:
	.string "¡Qué desánimo!$"

KantoRockTunnel_B1F_Text_Obj6_After:
	.string "Aquí abajo hay muchas rocas rompibles.$"

