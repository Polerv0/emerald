@ KantoSevenIsland_TanobyRuins: generado por tools/kanto/convert.py a partir de SevenIsland_TanobyRuins_Frlg. No editar a mano.
KantoSevenIsland_TanobyRuins_MapScripts::
	.byte 0

KantoSevenIsland_TanobyRuins_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_BRANDON, KantoSevenIsland_TanobyRuins_Text_Obj0_Intro, KantoSevenIsland_TanobyRuins_Text_Obj0_Defeat
	msgbox KantoSevenIsland_TanobyRuins_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoSevenIsland_TanobyRuins_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_BENJAMIN, KantoSevenIsland_TanobyRuins_Text_Obj1_Intro, KantoSevenIsland_TanobyRuins_Text_Obj1_Defeat
	msgbox KantoSevenIsland_TanobyRuins_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoSevenIsland_TanobyRuins_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_EDNA, KantoSevenIsland_TanobyRuins_Text_Obj2_Intro, KantoSevenIsland_TanobyRuins_Text_Obj2_Defeat
	msgbox KantoSevenIsland_TanobyRuins_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoSevenIsland_TanobyRuins_EventScript_Obj3::
	trainerbattle_single TRAINER_KANTO_CLIFFORD, KantoSevenIsland_TanobyRuins_Text_Obj3_Intro, KantoSevenIsland_TanobyRuins_Text_Obj3_Defeat
	msgbox KantoSevenIsland_TanobyRuins_Text_Obj3_After, MSGBOX_AUTOCLOSE
	end



KantoSevenIsland_TanobyRuins_Text_Obj0_Intro:
	.string "¿Sabes algo de esta cámara de piedra?$"

KantoSevenIsland_TanobyRuins_Text_Obj0_Defeat:
	.string "Oye, tampoco había que recurrir a la\n"
	.string "fuerza.$"

KantoSevenIsland_TanobyRuins_Text_Obj0_After:
	.string "Las RUINAS SETE tienen unos 1.500 años.\p"
	.string "Pero nadie ha conseguido averiguar cuál\n"
	.string "es su razón de ser.$"

KantoSevenIsland_TanobyRuins_Text_Obj1_Intro:
	.string "Dicen que aquí dentro duerme un mítico\n"
	.string "POKéMON.$"

KantoSevenIsland_TanobyRuins_Text_Obj1_Defeat:
	.string "A mí lo de los combates no se me da bien.$"

KantoSevenIsland_TanobyRuins_Text_Obj1_After:
	.string "Yo he oído que hay otras ruinas como\n"
	.string "éstas.\p"
	.string "¿Serán lugares de descanso de otros\n"
	.string "míticos POKéMON?$"

KantoSevenIsland_TanobyRuins_Text_Obj2_Intro:
	.string "CLEN está enseñándome a pintar.$"

KantoSevenIsland_TanobyRuins_Text_Obj2_Defeat:
	.string "Igual nos llaman la atención por haber\n"
	.string "hecho tanto ruido.$"

KantoSevenIsland_TanobyRuins_Text_Obj2_After:
	.string "Yo quería pintar un edificio antiguo.\p"
	.string "Por eso me trajo CLEN hasta aquí.$"

KantoSevenIsland_TanobyRuins_Text_Obj3_Intro:
	.string "Hoy, como complemento a la clase, hemos\n"
	.string "venido a visitar la cámara.$"

KantoSevenIsland_TanobyRuins_Text_Obj3_Defeat:
	.string "Qué barbaridad...$"

KantoSevenIsland_TanobyRuins_Text_Obj3_After:
	.string "Así que tú estudias a los POKéMON por\n"
	.string "tu cuenta...\p"
	.string "La verdad es que es digno de\n"
	.string "admiración...$"

