@ KantoSixIsland_WaterPath: generado por tools/kanto/convert.py a partir de SixIsland_WaterPath_Frlg. No editar a mano.
KantoSixIsland_WaterPath_MapScripts::
	.byte 0

KantoSixIsland_WaterPath_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_ROSE, KantoSixIsland_WaterPath_Text_Obj0_Intro, KantoSixIsland_WaterPath_Text_Obj0_Defeat
	msgbox KantoSixIsland_WaterPath_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoSixIsland_WaterPath_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_EDWARD, KantoSixIsland_WaterPath_Text_Obj1_Intro, KantoSixIsland_WaterPath_Text_Obj1_Defeat
	msgbox KantoSixIsland_WaterPath_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoSixIsland_WaterPath_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_SAMIR, KantoSixIsland_WaterPath_Text_Obj2_Intro, KantoSixIsland_WaterPath_Text_Obj2_Defeat
	msgbox KantoSixIsland_WaterPath_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoSixIsland_WaterPath_EventScript_Obj3::
	trainerbattle_single TRAINER_KANTO_DENISE, KantoSixIsland_WaterPath_Text_Obj3_Intro, KantoSixIsland_WaterPath_Text_Obj3_Defeat
	msgbox KantoSixIsland_WaterPath_Text_Obj3_After, MSGBOX_AUTOCLOSE
	end

KantoSixIsland_WaterPath_EventScript_Obj4::
	trainerbattle_single TRAINER_KANTO_MIU, KantoSixIsland_WaterPath_Text_Obj4_Intro, KantoSixIsland_WaterPath_Text_Obj4_Defeat
	msgbox KantoSixIsland_WaterPath_Text_Obj4_After, MSGBOX_AUTOCLOSE
	end

KantoSixIsland_WaterPath_EventScript_Obj5::
	trainerbattle_single TRAINER_KANTO_MIA, KantoSixIsland_WaterPath_Text_Obj5_Intro, KantoSixIsland_WaterPath_Text_Obj5_Defeat
	msgbox KantoSixIsland_WaterPath_Text_Obj5_After, MSGBOX_AUTOCLOSE
	end

KantoSixIsland_WaterPath_EventScript_Obj6::
	trainerbattle_single TRAINER_KANTO_EARL, KantoSixIsland_WaterPath_Text_Obj6_Intro, KantoSixIsland_WaterPath_Text_Obj6_Defeat
	msgbox KantoSixIsland_WaterPath_Text_Obj6_After, MSGBOX_AUTOCLOSE
	end

KantoSixIsland_WaterPath_EventScript_Obj7::
	finditem ITEM_ELIXIR
	end

KantoSixIsland_WaterPath_EventScript_Obj8::
	finditem ITEM_DRAGON_SCALE
	end

KantoSixIsland_WaterPath_EventScript_Sign0::
	msgbox KantoSixIsland_WaterPath_Text_Sign0, MSGBOX_SIGN
	end

KantoSixIsland_WaterPath_EventScript_Sign4::
	msgbox KantoSixIsland_WaterPath_Text_Sign4, MSGBOX_SIGN
	end



KantoSixIsland_WaterPath_Text_Obj0_Intro:
	.string "He llegado hasta aquí dejándome llevar\n"
	.string "por un agradable aroma.$"

KantoSixIsland_WaterPath_Text_Obj0_Defeat:
	.string "Ganas en encanto cuando muestras la\n"
	.string "fuerza que tienes.$"

KantoSixIsland_WaterPath_Text_Obj0_After:
	.string "Me gustaría ir al bosque que hay por\n"
	.string "ahí, pero...\p"
	.string "Está lleno de POKéMON del tipo BICHO, y\n"
	.string "me dan mucho miedo.$"

KantoSixIsland_WaterPath_Text_Obj1_Intro:
	.string "Practico en secreto para que no me vea\n"
	.string "nadie.$"

KantoSixIsland_WaterPath_Text_Obj1_Defeat:
	.string "No me habrá visto nadie, ¿no?$"

KantoSixIsland_WaterPath_Text_Obj1_After:
	.string "Como artista, no me gusta que nadie me\n"
	.string "vea cuando ensayo.$"

KantoSixIsland_WaterPath_Text_Obj2_Intro:
	.string "¿Perdona? ¿Que no te gusta la gente\n"
	.string "que hace natación como yo?\p"
	.string "¡No fastidies!$"

KantoSixIsland_WaterPath_Text_Obj2_Defeat:
	.string "¡Vale, me queda claro!$"

KantoSixIsland_WaterPath_Text_Obj2_After:
	.string "Vaya, no he conseguido dejar alto el\n"
	.string "pabellón de natación...$"

KantoSixIsland_WaterPath_Text_Obj3_Intro:
	.string "Como mi chico está siempre liado, me voy\n"
	.string "a nadar yo sola.$"

KantoSixIsland_WaterPath_Text_Obj3_Defeat:
	.string "¡Sabía que acabaría así!$"

KantoSixIsland_WaterPath_Text_Obj3_After:
	.string "Cuando mi chico está ocupado, me\n"
	.string "entretengo con los POKéMON que me dio.$"

KantoSixIsland_WaterPath_Text_Obj4_Intro:
	.string "MARU: ¡Queridos POKéMON! ¡Vamos a\n"
	.string "jugar!$"

KantoSixIsland_WaterPath_Text_Obj4_Defeat:
	.string "MARU: ¡Nooooo! ¡Mamiiiiiii!$"

KantoSixIsland_WaterPath_Text_Obj4_After:
	.string "MARU: Cuando pierdo me pongo muy\n"
	.string "triste...$"

KantoSixIsland_WaterPath_Text_Obj5_Intro:
	.string "MÍA: ¡Queridos POKéMON! ¡Vamos a luchar!$"

KantoSixIsland_WaterPath_Text_Obj5_Defeat:
	.string "MÍA: ¡Hay que ver cómo eres! ¡No está\n"
	.string "bien que ganes!$"

KantoSixIsland_WaterPath_Text_Obj5_After:
	.string "MÍA: Ooooh... Lo siento, queridos\n"
	.string "POKéMON...$"

KantoSixIsland_WaterPath_Text_Obj6_Intro:
	.string "Oye, ¿dónde están las montañas de esta\n"
	.string "zona?$"

KantoSixIsland_WaterPath_Text_Obj6_Defeat:
	.string "¡Me he perdido con tanta lucha!$"

KantoSixIsland_WaterPath_Text_Obj6_After:
	.string "¿Hay montañas por aquí o no?$"

KantoSixIsland_WaterPath_Text_Sign0:
	.string "Se busca el cuerno perdido.$"

KantoSixIsland_WaterPath_Text_Sign4:
	.string "VÍA ACUÁTICA\p"
	.string "LLEVA AL VALLE DE LAS RUINAS$"

