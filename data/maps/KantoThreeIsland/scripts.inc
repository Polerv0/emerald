@ KantoThreeIsland: generado por tools/kanto/convert.py a partir de ThreeIsland_Frlg. No editar a mano.
KantoThreeIsland_MapScripts::
	.byte 0

KantoThreeIsland_EventScript_Obj0::
	msgbox KantoThreeIsland_Text_Obj0, MSGBOX_NPC
	end

KantoThreeIsland_EventScript_Obj1::
	msgbox KantoThreeIsland_Text_Obj1, MSGBOX_NPC
	end

KantoThreeIsland_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_GOON, KantoThreeIsland_Text_Obj2_Intro, KantoThreeIsland_Text_Obj2_Defeat
	msgbox KantoThreeIsland_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoThreeIsland_EventScript_Obj3::
	trainerbattle_single TRAINER_KANTO_GOON_2, KantoThreeIsland_Text_Obj3_Intro, KantoThreeIsland_Text_Obj3_Defeat
	msgbox KantoThreeIsland_Text_Obj3_After, MSGBOX_AUTOCLOSE
	end

KantoThreeIsland_EventScript_Obj4::
	trainerbattle_single TRAINER_KANTO_GOON_3, KantoThreeIsland_Text_Obj4_Intro, KantoThreeIsland_Text_Obj4_Defeat
	msgbox KantoThreeIsland_Text_Obj4_After, MSGBOX_AUTOCLOSE
	end

KantoThreeIsland_EventScript_Obj5::
	trainerbattle_single TRAINER_KANTO_PAXTON, KantoThreeIsland_Text_Obj5_Intro, KantoThreeIsland_Text_Obj5_Defeat
	msgbox KantoThreeIsland_Text_Obj5_After, MSGBOX_AUTOCLOSE
	end

KantoThreeIsland_EventScript_Obj9::
	finditem ITEM_ZINC
	end

KantoThreeIsland_EventScript_Obj10::
	msgbox KantoThreeIsland_Text_Obj10, MSGBOX_NPC
	end

KantoThreeIsland_EventScript_Obj11::
	msgbox KantoThreeIsland_Text_Obj11, MSGBOX_NPC
	end

KantoThreeIsland_EventScript_Obj12::
	msgbox KantoThreeIsland_Text_Obj12, MSGBOX_NPC
	end

KantoThreeIsland_EventScript_Sign0::
	msgbox KantoThreeIsland_Text_Sign0, MSGBOX_SIGN
	end



KantoThreeIsland_Text_Obj0:
	.string "Tienes unos POKéMON espectaculares.\p"
	.string "¡Ojalá echaras a esos MOTORISTAS de la\n"
	.string "isla!$"

KantoThreeIsland_Text_Obj1:
	.string "Los MOTORISTAS dicen que la isla es\n"
	.string "suya.\p"
	.string "¡Y su jefe, el de la cabeza rapada, es el\n"
	.string "peor!$"

KantoThreeIsland_Text_Obj2_Intro:
	.string "Eh, eres muy valiente.\p"
	.string "Vas a salir perdiendo, pero...$"

KantoThreeIsland_Text_Obj2_Defeat:
	.string "¡¿Qué?!...\p"
	.string "Pero ¿tú de dónde sales?$"

KantoThreeIsland_Text_Obj2_After:
	.string "¡Que no se te ocurra reírte!$"

KantoThreeIsland_Text_Obj3_Intro:
	.string "Pero ¿tú no eres de KANTO?\p"
	.string "¡Pues deberías estar de nuestro lado!$"

KantoThreeIsland_Text_Obj3_Defeat:
	.string "Bueno, ¡ya está bien!$"

KantoThreeIsland_Text_Obj3_After:
	.string "Pero ¿a ti qué te pasa?\p"
	.string "¡Ya te vale!$"

KantoThreeIsland_Text_Obj4_Intro:
	.string "Le dijimos a nuestro jefe que viniera ¡y\n"
	.string "tú incordiando!\p"
	.string "¡Eres un petardo!$"

KantoThreeIsland_Text_Obj4_Defeat:
	.string "Ufff...$"

KantoThreeIsland_Text_Obj4_After:
	.string "Jefe, ¡no podemos dejar que nos saquen\n"
	.string "los colores!$"

KantoThreeIsland_Text_Obj5_Intro:
	.string "He estado observándote y creo que te\n"
	.string "has pasado.\p"
	.string "¿Pero tú, de parte de quién estás?\p"
	.string "Ahora te las quieres ver conmigo, ¿no?$"

KantoThreeIsland_Text_Obj5_Defeat:
	.string "Mira, ya me tienes harto.\p"
	.string "¡Nos piramos!$"

KantoThreeIsland_Text_Obj5_After:
	.string "¡Hala, que te lo pases bien en este\n"
	.string "petardo de isla!$"

KantoThreeIsland_Text_Obj10:
	.string "ISLA TERA es la isla más poblada de esta\n"
	.string "zona.\p"
	.string "Vale que no sea la más animada, pero\n"
	.string "mejor así que tener a los salvajes de\l"
	.string "las motos por aquí.$"

KantoThreeIsland_Text_Obj11:
	.string "Voy a entrenar a mi DODUO en el BOSQUE\n"
	.string "BAYA.\p"
	.string "Cuando evolucione, participaré en algún\n"
	.string "juego en ISLA SECUNDA.$"

KantoThreeIsland_Text_Obj12:
	.string "DODUO: ¡Dodu, odudodu!$"

KantoThreeIsland_Text_Sign0:
	.string "ISLA TERA\p"
	.string "Isla familiar para familiares.$"

