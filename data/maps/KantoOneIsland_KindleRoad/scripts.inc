@ KantoOneIsland_KindleRoad: generado por tools/kanto/convert.py a partir de OneIsland_KindleRoad_Frlg. No editar a mano.
KantoOneIsland_KindleRoad_MapScripts::
	.byte 0

KantoOneIsland_KindleRoad_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_MARIA, KantoOneIsland_KindleRoad_Text_Obj0_Intro, KantoOneIsland_KindleRoad_Text_Obj0_Defeat
	msgbox KantoOneIsland_KindleRoad_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoOneIsland_KindleRoad_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_ABIGAIL, KantoOneIsland_KindleRoad_Text_Obj1_Intro, KantoOneIsland_KindleRoad_Text_Obj1_Defeat
	msgbox KantoOneIsland_KindleRoad_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoOneIsland_KindleRoad_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_FINN, KantoOneIsland_KindleRoad_Text_Obj2_Intro, KantoOneIsland_KindleRoad_Text_Obj2_Defeat
	msgbox KantoOneIsland_KindleRoad_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoOneIsland_KindleRoad_EventScript_Obj3::
	trainerbattle_single TRAINER_KANTO_GARRETT, KantoOneIsland_KindleRoad_Text_Obj3_Intro, KantoOneIsland_KindleRoad_Text_Obj3_Defeat
	msgbox KantoOneIsland_KindleRoad_Text_Obj3_After, MSGBOX_AUTOCLOSE
	end

KantoOneIsland_KindleRoad_EventScript_Obj4::
	trainerbattle_single TRAINER_KANTO_TOMMY, KantoOneIsland_KindleRoad_Text_Obj4_Intro, KantoOneIsland_KindleRoad_Text_Obj4_Defeat
	msgbox KantoOneIsland_KindleRoad_Text_Obj4_After, MSGBOX_AUTOCLOSE
	end

KantoOneIsland_KindleRoad_EventScript_Obj5::
	trainerbattle_single TRAINER_KANTO_SHARON, KantoOneIsland_KindleRoad_Text_Obj5_Intro, KantoOneIsland_KindleRoad_Text_Obj5_Defeat
	msgbox KantoOneIsland_KindleRoad_Text_Obj5_After, MSGBOX_AUTOCLOSE
	end

KantoOneIsland_KindleRoad_EventScript_Obj6::
	trainerbattle_single TRAINER_KANTO_TANYA, KantoOneIsland_KindleRoad_Text_Obj6_Intro, KantoOneIsland_KindleRoad_Text_Obj6_Defeat
	msgbox KantoOneIsland_KindleRoad_Text_Obj6_After, MSGBOX_AUTOCLOSE
	end

KantoOneIsland_KindleRoad_EventScript_Obj7::
	trainerbattle_single TRAINER_KANTO_SHEA, KantoOneIsland_KindleRoad_Text_Obj7_Intro, KantoOneIsland_KindleRoad_Text_Obj7_Defeat
	msgbox KantoOneIsland_KindleRoad_Text_Obj7_After, MSGBOX_AUTOCLOSE
	end

KantoOneIsland_KindleRoad_EventScript_Obj8::
	trainerbattle_single TRAINER_KANTO_HUGH, KantoOneIsland_KindleRoad_Text_Obj8_Intro, KantoOneIsland_KindleRoad_Text_Obj8_Defeat
	msgbox KantoOneIsland_KindleRoad_Text_Obj8_After, MSGBOX_AUTOCLOSE
	end

KantoOneIsland_KindleRoad_EventScript_Obj9::
	trainerbattle_single TRAINER_KANTO_BRYCE, KantoOneIsland_KindleRoad_Text_Obj9_Intro, KantoOneIsland_KindleRoad_Text_Obj9_Defeat
	msgbox KantoOneIsland_KindleRoad_Text_Obj9_After, MSGBOX_AUTOCLOSE
	end

KantoOneIsland_KindleRoad_EventScript_Obj10::
	trainerbattle_single TRAINER_KANTO_CLAIRE, KantoOneIsland_KindleRoad_Text_Obj10_Intro, KantoOneIsland_KindleRoad_Text_Obj10_Defeat
	msgbox KantoOneIsland_KindleRoad_Text_Obj10_After, MSGBOX_AUTOCLOSE
	end

KantoOneIsland_KindleRoad_EventScript_Obj11::
	trainerbattle_single TRAINER_KANTO_MIK, KantoOneIsland_KindleRoad_Text_Obj11_Intro, KantoOneIsland_KindleRoad_Text_Obj11_Defeat
	msgbox KantoOneIsland_KindleRoad_Text_Obj11_After, MSGBOX_AUTOCLOSE
	end

KantoOneIsland_KindleRoad_EventScript_Obj12::
	trainerbattle_single TRAINER_KANTO_KIA, KantoOneIsland_KindleRoad_Text_Obj12_Intro, KantoOneIsland_KindleRoad_Text_Obj12_Defeat
	msgbox KantoOneIsland_KindleRoad_Text_Obj12_After, MSGBOX_AUTOCLOSE
	end

KantoOneIsland_KindleRoad_EventScript_Obj26::
	finditem ITEM_ETHER
	end

KantoOneIsland_KindleRoad_EventScript_Obj27::
	finditem ITEM_MAX_REPEL
	end

KantoOneIsland_KindleRoad_EventScript_Obj28::
	finditem ITEM_CARBOS
	end

KantoOneIsland_KindleRoad_EventScript_Sign0::
	msgbox KantoOneIsland_KindleRoad_Text_Sign0, MSGBOX_SIGN
	end

KantoOneIsland_KindleRoad_EventScript_Sign1::
	msgbox KantoOneIsland_KindleRoad_Text_Sign1, MSGBOX_SIGN
	end



KantoOneIsland_KindleRoad_Text_Obj0_Intro:
	.string "¡Hace un día espléndido! ¡El tiempo\n"
	.string "ideal para luchar!$"

KantoOneIsland_KindleRoad_Text_Obj0_Defeat:
	.string "¡Ayyyyyy!$"

KantoOneIsland_KindleRoad_Text_Obj0_After:
	.string "¡Bueno, por lo menos no me has quitado\n"
	.string "el maquillaje!$"

KantoOneIsland_KindleRoad_Text_Obj1_Intro:
	.string "Me estoy empezando a quemar...$"

KantoOneIsland_KindleRoad_Text_Obj1_Defeat:
	.string "¡Eres lo peor!$"

KantoOneIsland_KindleRoad_Text_Obj1_After:
	.string "Me gusta la ropa que llevas. Igual me\n"
	.string "convendría ponerme algo...$"

KantoOneIsland_KindleRoad_Text_Obj2_Intro:
	.string "Si lo miras desde aquí, parece que el MT.\n"
	.string "ASCUAS toca el cielo.$"

KantoOneIsland_KindleRoad_Text_Obj2_Defeat:
	.string "¡Ufff, eres fuerte!$"

KantoOneIsland_KindleRoad_Text_Obj2_After:
	.string "El cielo se puede observar muy bien en\n"
	.string "esta zona.$"

KantoOneIsland_KindleRoad_Text_Obj3_Intro:
	.string "¿Y he dejado de nadar para enfrentarme\n"
	.string "contigo?$"

KantoOneIsland_KindleRoad_Text_Obj3_Defeat:
	.string "¡Oye, oye, realmente eres\n"
	.string "impresionante!$"

KantoOneIsland_KindleRoad_Text_Obj3_After:
	.string "Te recomiendo que nades de vez en\n"
	.string "cuando y que no uses tanto SURF.$"

KantoOneIsland_KindleRoad_Text_Obj4_Intro:
	.string "¡Eh, un momento! ¡Acaba de picar uno\n"
	.string "enorme!$"

KantoOneIsland_KindleRoad_Text_Obj4_Defeat:
	.string "¡Lo he vuelto a perder!$"

KantoOneIsland_KindleRoad_Text_Obj4_After:
	.string "¡No sólo he perdido, también me he\n"
	.string "quedado sin el ejemplar de antes!$"

KantoOneIsland_KindleRoad_Text_Obj5_Intro:
	.string "¿Me echas una mano con mi\n"
	.string "entrenamiento?$"

KantoOneIsland_KindleRoad_Text_Obj5_Defeat:
	.string "Me has ganado por muy poco.$"

KantoOneIsland_KindleRoad_Text_Obj5_After:
	.string "Está claro que sabes lo que haces. ¡Te\n"
	.string "admiro!$"

KantoOneIsland_KindleRoad_Text_Obj6_Intro:
	.string "No hay un solo día en el que no me\n"
	.string "entrene.$"

KantoOneIsland_KindleRoad_Text_Obj6_Defeat:
	.string "¡Qué forma tan tonta de perder!$"

KantoOneIsland_KindleRoad_Text_Obj6_After:
	.string "¡A partir de ahora me entrenaré más!$"

KantoOneIsland_KindleRoad_Text_Obj7_Intro:
	.string "Cada mañana, antes de desayunar, rodeo\n"
	.string "a nado la isla.$"

KantoOneIsland_KindleRoad_Text_Obj7_Defeat:
	.string "Agggg... Agggg...$"

KantoOneIsland_KindleRoad_Text_Obj7_After:
	.string "He perdido porque esta mañana corrí\n"
	.string "mucho y estoy cansado.$"

KantoOneIsland_KindleRoad_Text_Obj8_Intro:
	.string "Para luchar hay que ir vestido en\n"
	.string "condiciones, ¡y no como tú!$"

KantoOneIsland_KindleRoad_Text_Obj8_Defeat:
	.string "¡¿Por qué?!$"

KantoOneIsland_KindleRoad_Text_Obj8_After:
	.string "Hasta los profesionales de las artes\n"
	.string "marciales nos preocupamos de la moda\l"
	.string "últimamente.$"

KantoOneIsland_KindleRoad_Text_Obj9_Intro:
	.string "Cuando se está al aire libre, todo sabe\n"
	.string "mucho mejor.$"

KantoOneIsland_KindleRoad_Text_Obj9_Defeat:
	.string "¡Hala!$"

KantoOneIsland_KindleRoad_Text_Obj9_After:
	.string "¿Sabías que el agua de las zonas\n"
	.string "volcánicas es muy buena?$"

KantoOneIsland_KindleRoad_Text_Obj10_Intro:
	.string "La comida ha sido demasiado abundante.\n"
	.string "¿Luchamos?$"

KantoOneIsland_KindleRoad_Text_Obj10_Defeat:
	.string "¡Sí que he quemado calorías!$"

KantoOneIsland_KindleRoad_Text_Obj10_After:
	.string "¿Qué hago? ¡Otra vez tengo hambre!$"

KantoOneIsland_KindleRoad_Text_Obj11_Intro:
	.string "FER: ¡Junto a PÍA no tengo miedo de\n"
	.string "nada!$"

KantoOneIsland_KindleRoad_Text_Obj11_Defeat:
	.string "FER: ¡Buaaaah, eres demasiado!$"

KantoOneIsland_KindleRoad_Text_Obj11_After:
	.string "FER: ¿Cómo ha podido fallar nuestro\n"
	.string "equipo?$"

KantoOneIsland_KindleRoad_Text_Obj12_Intro:
	.string "PÍA: ¡Mi hermano mayor y yo hacemos un\n"
	.string "equipo increíble!$"

KantoOneIsland_KindleRoad_Text_Obj12_Defeat:
	.string "PÍA: ¡No me lo puedo creer!$"

KantoOneIsland_KindleRoad_Text_Obj12_After:
	.string "PÍA: ¿Cómo puede haber alguien mejor\n"
	.string "que mi hermano?$"

KantoOneIsland_KindleRoad_Text_Sign0:
	.string "BALNEARIO ASCUAS\p"
	.string "Enciende la llama que hay en ti.$"

KantoOneIsland_KindleRoad_Text_Sign1:
	.string "Éste es el CAMINO CANDENTE.\p"
	.string "Conduce al MT. ASCUAS.$"

