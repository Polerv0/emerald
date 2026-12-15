@ KantoThreeIsland_BondBridge: generado por tools/kanto/convert.py a partir de ThreeIsland_BondBridge_Frlg. No editar a mano.
KantoThreeIsland_BondBridge_MapScripts::
	.byte 0

KantoThreeIsland_BondBridge_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_NIKKI, KantoThreeIsland_BondBridge_Text_Obj0_Intro, KantoThreeIsland_BondBridge_Text_Obj0_Defeat
	msgbox KantoThreeIsland_BondBridge_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoThreeIsland_BondBridge_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_VIOLET, KantoThreeIsland_BondBridge_Text_Obj1_Intro, KantoThreeIsland_BondBridge_Text_Obj1_Defeat
	msgbox KantoThreeIsland_BondBridge_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoThreeIsland_BondBridge_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_AMIRA, KantoThreeIsland_BondBridge_Text_Obj2_Intro, KantoThreeIsland_BondBridge_Text_Obj2_Defeat
	msgbox KantoThreeIsland_BondBridge_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoThreeIsland_BondBridge_EventScript_Obj3::
	trainerbattle_single TRAINER_KANTO_ALEXIS, KantoThreeIsland_BondBridge_Text_Obj3_Intro, KantoThreeIsland_BondBridge_Text_Obj3_Defeat
	msgbox KantoThreeIsland_BondBridge_Text_Obj3_After, MSGBOX_AUTOCLOSE
	end

KantoThreeIsland_BondBridge_EventScript_Obj4::
	trainerbattle_single TRAINER_KANTO_TISHA, KantoThreeIsland_BondBridge_Text_Obj4_Intro, KantoThreeIsland_BondBridge_Text_Obj4_Defeat
	msgbox KantoThreeIsland_BondBridge_Text_Obj4_After, MSGBOX_AUTOCLOSE
	end

KantoThreeIsland_BondBridge_EventScript_Obj5::
	trainerbattle_single TRAINER_KANTO_JOY, KantoThreeIsland_BondBridge_Text_Obj5_Intro, KantoThreeIsland_BondBridge_Text_Obj5_Defeat
	msgbox KantoThreeIsland_BondBridge_Text_Obj5_After, MSGBOX_AUTOCLOSE
	end

KantoThreeIsland_BondBridge_EventScript_Obj6::
	trainerbattle_single TRAINER_KANTO_MEG, KantoThreeIsland_BondBridge_Text_Obj6_Intro, KantoThreeIsland_BondBridge_Text_Obj6_Defeat
	msgbox KantoThreeIsland_BondBridge_Text_Obj6_After, MSGBOX_AUTOCLOSE
	end

KantoThreeIsland_BondBridge_EventScript_Sign0::
	msgbox KantoThreeIsland_BondBridge_Text_Sign0, MSGBOX_SIGN
	end

KantoThreeIsland_BondBridge_EventScript_Sign4::
	msgbox KantoThreeIsland_BondBridge_Text_Sign4, MSGBOX_SIGN
	end



KantoThreeIsland_BondBridge_Text_Obj0_Intro:
	.string "El intenso olor a sal del mar, aaaah... me\n"
	.string "llega al corazón.$"

KantoThreeIsland_BondBridge_Text_Obj0_Defeat:
	.string "Pero ahora me huele... ¡a derrota!$"

KantoThreeIsland_BondBridge_Text_Obj0_After:
	.string "¿No serán tus POKéMON los que huelen\n"
	.string "mal?$"

KantoThreeIsland_BondBridge_Text_Obj1_Intro:
	.string "¿Por qué vas con tanta prisa?$"

KantoThreeIsland_BondBridge_Text_Obj1_Defeat:
	.string "¡Estás entrenando a tus POKéMON de\n"
	.string "maravilla!$"

KantoThreeIsland_BondBridge_Text_Obj1_After:
	.string "Si sigues el camino que llevas, llegarás\n"
	.string "al BOSQUE BAYA.$"

KantoThreeIsland_BondBridge_Text_Obj2_Intro:
	.string "Mi mami me ha dicho que no debo nadar\n"
	.string "sin flotador.$"

KantoThreeIsland_BondBridge_Text_Obj2_Defeat:
	.string "¡Buaaaaa! ¡Buaaaaaaaaaaa!$"

KantoThreeIsland_BondBridge_Text_Obj2_After:
	.string "Este año, seguro que aprendo a nadar\n"
	.string "sola.$"

KantoThreeIsland_BondBridge_Text_Obj3_Intro:
	.string "¡POKéMON, POKéMON! ¡A mí me gustan los\n"
	.string "POKéMON!$"

KantoThreeIsland_BondBridge_Text_Obj3_Defeat:
	.string "¿Qué ha pasado?$"

KantoThreeIsland_BondBridge_Text_Obj3_After:
	.string "¿Mis POKéMON me han fallado?$"

KantoThreeIsland_BondBridge_Text_Obj4_Intro:
	.string "¡No, no, déjame, por favor! ¡Déjame en\n"
	.string "paz!$"

KantoThreeIsland_BondBridge_Text_Obj4_Defeat:
	.string "Vale, has ganado, ¿te irás ahora?$"

KantoThreeIsland_BondBridge_Text_Obj4_After:
	.string "¡Un POKéMON me ha enganchado por el\n"
	.string "bañador!\p"
	.string "¡No me puedo mover!$"

KantoThreeIsland_BondBridge_Text_Obj5_Intro:
	.string "FELI: Te vamos a enseñar cuál es\n"
	.string "nuestro POKéMON preferido.$"

KantoThreeIsland_BondBridge_Text_Obj5_Defeat:
	.string "FELI: Oh..., MATI...$"

KantoThreeIsland_BondBridge_Text_Obj5_After:
	.string "FELI: Bueno, me lo he pasado bien.\n"
	.string "Espero que podamos repetirlo.$"

KantoThreeIsland_BondBridge_Text_Obj6_Intro:
	.string "MATI: Te vamos a enseñar cuál es\n"
	.string "nuestro POKéMON favorito.$"

KantoThreeIsland_BondBridge_Text_Obj6_Defeat:
	.string "MATI: Oh..., FELI...$"

KantoThreeIsland_BondBridge_Text_Obj6_After:
	.string "MATI: FELI, ¿te lo has pasado bien?$"

KantoThreeIsland_BondBridge_Text_Sign0:
	.string "HACIA EL BOSQUE BAYA$"

KantoThreeIsland_BondBridge_Text_Sign4:
	.string "PUENTE UNIÓN\p"
	.string "Crucen con cuidado.\p"
	.string "HACIA EL BOSQUE BAYA$"

