@ KantoMtMoon_1F: generado por tools/kanto/convert.py a partir de MtMoon_1F_Frlg. No editar a mano.
KantoMtMoon_1F_MapScripts::
	.byte 0

KantoMtMoon_1F_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_IRIS, KantoMtMoon_1F_Text_Obj0_Intro, KantoMtMoon_1F_Text_Obj0_Defeat
	msgbox KantoMtMoon_1F_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoMtMoon_1F_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_JOVAN, KantoMtMoon_1F_Text_Obj2_Intro, KantoMtMoon_1F_Text_Obj2_Defeat
	msgbox KantoMtMoon_1F_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoMtMoon_1F_EventScript_Obj3::
	trainerbattle_single TRAINER_KANTO_MIRIAM, KantoMtMoon_1F_Text_Obj3_Intro, KantoMtMoon_1F_Text_Obj3_Defeat
	msgbox KantoMtMoon_1F_Text_Obj3_After, MSGBOX_AUTOCLOSE
	end

KantoMtMoon_1F_EventScript_Obj5::
	trainerbattle_single TRAINER_KANTO_JOSH, KantoMtMoon_1F_Text_Obj5_Intro, KantoMtMoon_1F_Text_Obj5_Defeat
	msgbox KantoMtMoon_1F_Text_Obj5_After, MSGBOX_AUTOCLOSE
	end

KantoMtMoon_1F_EventScript_Obj6::
	trainerbattle_single TRAINER_KANTO_MARCOS, KantoMtMoon_1F_Text_Obj6_Intro, KantoMtMoon_1F_Text_Obj6_Defeat
	msgbox KantoMtMoon_1F_Text_Obj6_After, MSGBOX_AUTOCLOSE
	end

KantoMtMoon_1F_EventScript_Obj8::
	finditem ITEM_MOON_STONE
	end

KantoMtMoon_1F_EventScript_Obj9::
	finditem ITEM_MAX_POTION
	end

KantoMtMoon_1F_EventScript_Obj10::
	finditem ITEM_RARE_CANDY
	end

KantoMtMoon_1F_EventScript_Obj12::
	finditem ITEM_MOON_STONE
	end

KantoMtMoon_1F_EventScript_Obj13::
	msgbox KantoMtMoon_1F_Text_Obj13, MSGBOX_NPC
	end

KantoMtMoon_1F_EventScript_Sign0::
	msgbox KantoMtMoon_1F_Text_Sign0, MSGBOX_SIGN
	end



KantoMtMoon_1F_Text_Obj0_Intro:
	.string "¡Busco CLEFAIRY! ¿Has visto alguno?$"

KantoMtMoon_1F_Text_Obj0_Defeat:
	.string "¡Ay! ¡No era un CLEFAIRY!$"

KantoMtMoon_1F_Text_Obj0_After:
	.string "Dicen que los CLEFAIRY bailan a la luz\n"
	.string "de la luna.$"

KantoMtMoon_1F_Text_Obj2_Intro:
	.string "Estoy estudiando los meteoritos del\n"
	.string "MONTE MOON. ¡No me molestes!$"

KantoMtMoon_1F_Text_Obj2_Defeat:
	.string "Mis cálculos han fallado…$"

KantoMtMoon_1F_Text_Obj2_After:
	.string "Los meteoritos atraen a POKéMON de\n"
	.string "otros mundos.$"

KantoMtMoon_1F_Text_Obj3_Intro:
	.string "¡Me he perdido en la cueva! ¡Combate\n"
	.string "conmigo para distraerme!$"

KantoMtMoon_1F_Text_Obj3_Defeat:
	.string "¡Sigo perdida!$"

KantoMtMoon_1F_Text_Obj3_After:
	.string "¿La salida está por aquí? … ¿O por allí?$"

KantoMtMoon_1F_Text_Obj5_Intro:
	.string "¡Los ZUBAT no me dejan en paz! ¡Me\n"
	.string "desahogaré contigo!$"

KantoMtMoon_1F_Text_Obj5_Defeat:
	.string "¡Ni los ZUBAT ni tú me dejáis en paz!$"

KantoMtMoon_1F_Text_Obj5_After:
	.string "Voy a comprar REPELENTES. Muchos.$"

KantoMtMoon_1F_Text_Obj6_Intro:
	.string "¡Ja, ja! ¡Las montañas son mi casa!$"

KantoMtMoon_1F_Text_Obj6_Defeat:
	.string "¡Me has derrumbado!$"

KantoMtMoon_1F_Text_Obj6_After:
	.string "Un buen montañero nunca se rinde.$"

KantoMtMoon_1F_Text_Obj13:
	.string "Hay quien dice que en lo más hondo del\n"
	.string "MONTE MOON cayó un meteorito.\p"
	.string "Yo solo he encontrado ZUBAT.$"

KantoMtMoon_1F_Text_Sign0:
	.string "¡Cuidado con los ZUBAT!\p"
	.string "Si te molestan, usa REPELENTE.$"

