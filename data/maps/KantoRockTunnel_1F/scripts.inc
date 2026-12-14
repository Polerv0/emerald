@ KantoRockTunnel_1F: generado por tools/kanto/convert.py a partir de RockTunnel_1F_Frlg. No editar a mano.
KantoRockTunnel_1F_MapScripts::
	.byte 0

KantoRockTunnel_1F_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_LEAH, KantoRockTunnel_1F_Text_Obj2_Intro, KantoRockTunnel_1F_Text_Obj2_Defeat
	msgbox KantoRockTunnel_1F_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoRockTunnel_1F_EventScript_Obj3::
	trainerbattle_single TRAINER_KANTO_LUCAS, KantoRockTunnel_1F_Text_Obj3_Intro, KantoRockTunnel_1F_Text_Obj3_Defeat
	msgbox KantoRockTunnel_1F_Text_Obj3_After, MSGBOX_AUTOCLOSE
	end

KantoRockTunnel_1F_EventScript_Obj4::
	trainerbattle_single TRAINER_KANTO_OLIVER, KantoRockTunnel_1F_Text_Obj4_Intro, KantoRockTunnel_1F_Text_Obj4_Defeat
	msgbox KantoRockTunnel_1F_Text_Obj4_After, MSGBOX_AUTOCLOSE
	end

KantoRockTunnel_1F_EventScript_Obj6::
	trainerbattle_single TRAINER_KANTO_ASHTON, KantoRockTunnel_1F_Text_Obj6_Intro, KantoRockTunnel_1F_Text_Obj6_Defeat
	msgbox KantoRockTunnel_1F_Text_Obj6_After, MSGBOX_AUTOCLOSE
	end

KantoRockTunnel_1F_EventScript_Obj8::
	finditem ITEM_PEARL
	end

KantoRockTunnel_1F_EventScript_Obj9::
	finditem ITEM_ESCAPE_ROPE
	end

KantoRockTunnel_1F_EventScript_Sign0::
	msgbox KantoRockTunnel_1F_Text_Sign0, MSGBOX_SIGN
	end



KantoRockTunnel_1F_Text_Obj2_Intro:
	.string "¡Me he perdido! ¿Me ayudas? … ¡Primero\n"
	.string "combatimos!$"

KantoRockTunnel_1F_Text_Obj2_Defeat:
	.string "¡Sigo perdida!$"

KantoRockTunnel_1F_Text_Obj2_After:
	.string "Creo que la salida está por allí… o por\n"
	.string "allá.$"

KantoRockTunnel_1F_Text_Obj3_Intro:
	.string "¡Este túnel es mi casa!$"

KantoRockTunnel_1F_Text_Obj3_Defeat:
	.string "¡Me has echado de casa!$"

KantoRockTunnel_1F_Text_Obj3_After:
	.string "Hay escaleras que bajan al sótano.$"

KantoRockTunnel_1F_Text_Obj4_Intro:
	.string "¡Mis ONIX cavaron este túnel! … Es\n"
	.string "broma.$"

KantoRockTunnel_1F_Text_Obj4_Defeat:
	.string "¡Hundido!$"

KantoRockTunnel_1F_Text_Obj4_After:
	.string "Lo cavaron los STEELIX. Eso no es\n"
	.string "broma.$"

KantoRockTunnel_1F_Text_Obj6_Intro:
	.string "¡Busco POKéMON fósiles por aquí!$"

KantoRockTunnel_1F_Text_Obj6_Defeat:
	.string "¡Me has dejado fosilizado!$"

KantoRockTunnel_1F_Text_Obj6_After:
	.string "Los fósiles se reviven en ISLA CANELA.$"

KantoRockTunnel_1F_Text_Sign0:
	.string "TÚNEL ROCA\p"
	.string "RUTA 10 - PUEBLO LAVANDA$"

