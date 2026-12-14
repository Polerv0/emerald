@ KantoViridianForest: generado por tools/kanto/convert.py a partir de ViridianForest_Frlg. No editar a mano.
KantoViridianForest_MapScripts::
	.byte 0

KantoViridianForest_EventScript_Obj0::
	msgbox KantoViridianForest_Text_Obj0, MSGBOX_NPC
	end

KantoViridianForest_EventScript_Obj1::
	msgbox KantoViridianForest_Text_Obj1, MSGBOX_NPC
	end

KantoViridianForest_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_RICK, KantoViridianForest_Text_Obj2_Intro, KantoViridianForest_Text_Obj2_Defeat
	msgbox KantoViridianForest_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoViridianForest_EventScript_Obj3::
	trainerbattle_single TRAINER_KANTO_DOUG, KantoViridianForest_Text_Obj3_Intro, KantoViridianForest_Text_Obj3_Defeat
	msgbox KantoViridianForest_Text_Obj3_After, MSGBOX_AUTOCLOSE
	end

KantoViridianForest_EventScript_Obj4::
	trainerbattle_single TRAINER_KANTO_SAMMY, KantoViridianForest_Text_Obj4_Intro, KantoViridianForest_Text_Obj4_Defeat
	msgbox KantoViridianForest_Text_Obj4_After, MSGBOX_AUTOCLOSE
	end

KantoViridianForest_EventScript_Obj5::
	finditem ITEM_ULTRA_BALL
	end

KantoViridianForest_EventScript_Obj6::
	finditem ITEM_FULL_HEAL
	end

KantoViridianForest_EventScript_Obj7::
	finditem ITEM_MAX_POTION
	end

KantoViridianForest_EventScript_Obj8::
	trainerbattle_single TRAINER_KANTO_ANTHONY, KantoViridianForest_Text_Obj8_Intro, KantoViridianForest_Text_Obj8_Defeat
	msgbox KantoViridianForest_Text_Obj8_After, MSGBOX_AUTOCLOSE
	end

KantoViridianForest_EventScript_Obj9::
	trainerbattle_single TRAINER_KANTO_CHARLIE, KantoViridianForest_Text_Obj9_Intro, KantoViridianForest_Text_Obj9_Defeat
	msgbox KantoViridianForest_Text_Obj9_After, MSGBOX_AUTOCLOSE
	end

KantoViridianForest_EventScript_Obj10::
	finditem ITEM_RARE_CANDY
	end

KantoViridianForest_EventScript_Sign0::
	msgbox KantoViridianForest_Text_Sign0, MSGBOX_SIGN
	end

KantoViridianForest_EventScript_Sign1::
	msgbox KantoViridianForest_Text_Sign1, MSGBOX_SIGN
	end

KantoViridianForest_EventScript_Sign2::
	msgbox KantoViridianForest_Text_Sign2, MSGBOX_SIGN
	end

KantoViridianForest_EventScript_Sign3::
	msgbox KantoViridianForest_Text_Sign3, MSGBOX_SIGN
	end

KantoViridianForest_EventScript_Sign4::
	msgbox KantoViridianForest_Text_Sign4, MSGBOX_SIGN
	end

KantoViridianForest_EventScript_Sign5::
	msgbox KantoViridianForest_Text_Sign5, MSGBOX_SIGN
	end



KantoViridianForest_Text_Obj0:
	.string "Estoy buscando un PIKACHU, pero son\n"
	.string "muy difíciles de encontrar.$"

KantoViridianForest_Text_Obj1:
	.string "Si te cansas de los combates, usa un\n"
	.string "REPELENTE.\p"
	.string "Bueno, aquí los CAZABICHOS no te\n"
	.string "dejarán escapar…$"

KantoViridianForest_Text_Obj2_Intro:
	.string "¡Eh! ¡Tú! ¡Has entrado en mi territorio\n"
	.string "de caza!$"

KantoViridianForest_Text_Obj2_Defeat:
	.string "¡No puede ser! ¡Mis bichos!$"

KantoViridianForest_Text_Obj2_After:
	.string "Tendré que buscar bichos más fuertes.$"

KantoViridianForest_Text_Obj3_Intro:
	.string "¡Los POKéMON bicho son los mejores! ¡Te\n"
	.string "lo voy a demostrar!$"

KantoViridianForest_Text_Obj3_Defeat:
	.string "Vale, vale… Eres muy fuerte.$"

KantoViridianForest_Text_Obj3_After:
	.string "Mis bichos evolucionan muy rápido. ¡La\n"
	.string "próxima vez será distinto!$"

KantoViridianForest_Text_Obj4_Intro:
	.string "¡Te estaba esperando, CAMPEÓN de\n"
	.string "HOENN!$"

KantoViridianForest_Text_Obj4_Defeat:
	.string "¡Uf! Ya veo por qué eres CAMPEÓN.$"

KantoViridianForest_Text_Obj4_After:
	.string "Voy a contarles a todos que me ganó un\n"
	.string "CAMPEÓN.$"

KantoViridianForest_Text_Obj8_Intro:
	.string "¡Mi SCIZOR acaba de evolucionar! ¡Vamos\n"
	.string "a probarlo!$"

KantoViridianForest_Text_Obj8_Defeat:
	.string "Mi SCIZOR necesita más entrenamiento…$"

KantoViridianForest_Text_Obj8_After:
	.string "Cambiar de forma no basta. Hay que\n"
	.string "entrenar.$"

KantoViridianForest_Text_Obj9_Intro:
	.string "¡Shhh! Estoy cazando… ¡Bah, mejor\n"
	.string "combatimos!$"

KantoViridianForest_Text_Obj9_Defeat:
	.string "¡Me has espantado todos los bichos!$"

KantoViridianForest_Text_Obj9_After:
	.string "Ahora tendré que empezar a cazar de\n"
	.string "nuevo.$"

KantoViridianForest_Text_Sign0:
	.string "TRUCOS DEL ENTRENADOR\p"
	.string "Los POKéMON bicho evolucionan muy\n"
	.string "deprisa.$"

KantoViridianForest_Text_Sign1:
	.string "TRUCOS DEL ENTRENADOR\p"
	.string "Para no huir de un combate, ¡no huyas! …\n"
	.string "Así de fácil.$"

KantoViridianForest_Text_Sign2:
	.string "TRUCOS DEL ENTRENADOR\p"
	.string "Los movimientos de tipo fuego y volador\n"
	.string "son muy eficaces contra los bichos.$"

KantoViridianForest_Text_Sign3:
	.string "SALIDA DEL BOSQUE\p"
	.string "CIUDAD PLATEADA al norte.$"

KantoViridianForest_Text_Sign4:
	.string "TRUCOS DEL ENTRENADOR\p"
	.string "Debilita a un POKéMON salvaje antes de\n"
	.string "lanzarle una POKé BALL.$"

KantoViridianForest_Text_Sign5:
	.string "BOSQUE VERDE\p"
	.string "Cuidado: entrenadores de bichos muy\n"
	.string "aficionados.$"

