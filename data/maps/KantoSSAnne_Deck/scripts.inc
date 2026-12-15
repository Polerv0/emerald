@ KantoSSAnne_Deck: generado por tools/kanto/convert.py a partir de SSAnne_Deck_Frlg. No editar a mano.
KantoSSAnne_Deck_MapScripts::
	.byte 0

KantoSSAnne_Deck_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_TREVOR, KantoSSAnne_Deck_Text_Obj0_Intro, KantoSSAnne_Deck_Text_Obj0_Defeat
	msgbox KantoSSAnne_Deck_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoSSAnne_Deck_EventScript_Obj1::
	msgbox KantoSSAnne_Deck_Text_Obj1, MSGBOX_NPC
	end

KantoSSAnne_Deck_EventScript_Obj2::
	msgbox KantoSSAnne_Deck_Text_Obj2, MSGBOX_NPC
	end

KantoSSAnne_Deck_EventScript_Obj3::
	trainerbattle_single TRAINER_KANTO_EDMOND, KantoSSAnne_Deck_Text_Obj3_Intro, KantoSSAnne_Deck_Text_Obj3_Defeat
	msgbox KantoSSAnne_Deck_Text_Obj3_After, MSGBOX_AUTOCLOSE
	end

KantoSSAnne_Deck_EventScript_Obj4::
	msgbox KantoSSAnne_Deck_Text_Obj4, MSGBOX_NPC
	end



KantoSSAnne_Deck_Text_Obj0_Intro:
	.string "¡Eh, hola! ¿Tienes mareo?$"

KantoSSAnne_Deck_Text_Obj0_Defeat:
	.string "¡No he estado muy atento!$"

KantoSSAnne_Deck_Text_Obj0_After:
	.string "Mi papá decía que hay 100 tipos de\n"
	.string "POKéMON. Pero yo creo que hay más.$"

KantoSSAnne_Deck_Text_Obj1:
	.string "¡Uff! Me siento fatal…\p"
	.string "He salido a tomar el aire.$"

KantoSSAnne_Deck_Text_Obj2:
	.string "¡Limpiar las cubiertas es un trabajo\n"
	.string "duro!$"

KantoSSAnne_Deck_Text_Obj3_Intro:
	.string "¡Eh, colega!\p"
	.string "¡Bailemos una jota!$"

KantoSSAnne_Deck_Text_Obj3_Defeat:
	.string "¡Eres impresionante!$"

KantoSSAnne_Deck_Text_Obj3_After:
	.string "¿Cuántos tipos de POKéMON crees que\n"
	.string "hay?$"

KantoSSAnne_Deck_Text_Obj4:
	.string "¡El S.S. ANNE se queda una temporada en\n"
	.string "CARMÍN! ¡Fiesta todas las noches!$"

