@ KantoOneIsland_KindleRoad_EmberSpa: generado por tools/kanto/convert.py a partir de OneIsland_KindleRoad_EmberSpa_Frlg. No editar a mano.
KantoOneIsland_KindleRoad_EmberSpa_MapScripts::
	.byte 0

KantoOneIsland_KindleRoad_EmberSpa_EventScript_Obj1::
	msgbox KantoOneIsland_KindleRoad_EmberSpa_Text_Obj1, MSGBOX_NPC
	end

KantoOneIsland_KindleRoad_EmberSpa_EventScript_Obj2::
	msgbox KantoOneIsland_KindleRoad_EmberSpa_Text_Obj2, MSGBOX_NPC
	end

KantoOneIsland_KindleRoad_EmberSpa_EventScript_Obj3::
	msgbox KantoOneIsland_KindleRoad_EmberSpa_Text_Obj3, MSGBOX_NPC
	end

KantoOneIsland_KindleRoad_EmberSpa_EventScript_Obj4::
	msgbox KantoOneIsland_KindleRoad_EmberSpa_Text_Obj4, MSGBOX_NPC
	end

KantoOneIsland_KindleRoad_EmberSpa_EventScript_Obj5::
	msgbox KantoOneIsland_KindleRoad_EmberSpa_Text_Obj5, MSGBOX_NPC
	end

KantoOneIsland_KindleRoad_EmberSpa_EventScript_Rest::
	lock
	faceplayer
	msgbox KantoOneIsland_KindleRoad_EmberSpa_Text_Rest, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	playfanfare MUS_HEAL
	waitfanfare
	special HealPlayerParty
	fadescreen FADE_FROM_BLACK
	msgbox KantoOneIsland_KindleRoad_EmberSpa_Text_Rested, MSGBOX_DEFAULT
	release
	end


KantoOneIsland_KindleRoad_EmberSpa_Text_Obj1:
	.string "La mejor parte del baño viene cuando me\n"
	.string "salgo del agua.\p"
	.string "No hay nada como tomar un buen plato de\n"
	.string "sopa de pescado caliente para\l"
	.string "conservar el calorcito. Mmm...$"

KantoOneIsland_KindleRoad_EmberSpa_Text_Obj2:
	.string "Tras un duro día de entrenamiento, no\n"
	.string "hay nada como un buen baño termal.\p"
	.string "BRUNO, ejemplo al que sigo, viene al\n"
	.string "BALNEARIO cada vez que puede.\p"
	.string "No sólo para recuperarse él, también lo\n"
	.string "hace por sus POKéMON.$"

KantoOneIsland_KindleRoad_EmberSpa_Text_Obj3:
	.string "¿Has visto cómo tengo la piel? Suave y\n"
	.string "tersa como la de un bebé.\p"
	.string "¡Las aguas termales me están dejando\n"
	.string "hecha una rosa!$"

KantoOneIsland_KindleRoad_EmberSpa_Text_Obj4:
	.string "Las aguas termales tienen una relación\n"
	.string "estrecha con los volcanes.\p"
	.string "Yo fui quien montó el BALNEARIO ASCUAS\n"
	.string "hace unos años.\p"
	.string "En enormes cantos que había, hice las\n"
	.string "piscinas termales picando la piedra con\l"
	.string "mis propias manos.$"

KantoOneIsland_KindleRoad_EmberSpa_Text_Obj5:
	.string "Dicen que los baños termales son\n"
	.string "terapéuticos.$"

KantoOneIsland_KindleRoad_EmberSpa_Text_Rest:
	.string "¡Mmmmm! ¡Qué maravilla!\p"
	.string "¡Ooooooooh! ¡Esto es vida! ¡Es de lo más\n"
	.string "reconfortante!\p"
	.string "Quédate aquí un ratito y relájate. Qué\n"
	.string "agradable sentir el calor...$"

KantoOneIsland_KindleRoad_EmberSpa_Text_Rested:
	.string "¡No me digas que no! Tus POKéMON han\n"
	.string "quedado como nuevos.$"

