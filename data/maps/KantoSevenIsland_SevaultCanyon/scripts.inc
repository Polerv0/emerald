@ KantoSevenIsland_SevaultCanyon: generado por tools/kanto/convert.py a partir de SevenIsland_SevaultCanyon_Frlg. No editar a mano.
KantoSevenIsland_SevaultCanyon_MapScripts::
	.byte 0

KantoSevenIsland_SevaultCanyon_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_CYNDY, KantoSevenIsland_SevaultCanyon_Text_Obj0_Intro, KantoSevenIsland_SevaultCanyon_Text_Obj0_Defeat
	msgbox KantoSevenIsland_SevaultCanyon_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoSevenIsland_SevaultCanyon_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_EVAN, KantoSevenIsland_SevaultCanyon_Text_Obj1_Intro, KantoSevenIsland_SevaultCanyon_Text_Obj1_Defeat
	msgbox KantoSevenIsland_SevaultCanyon_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoSevenIsland_SevaultCanyon_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_JACKSON, KantoSevenIsland_SevaultCanyon_Text_Obj2_Intro, KantoSevenIsland_SevaultCanyon_Text_Obj2_Defeat
	msgbox KantoSevenIsland_SevaultCanyon_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoSevenIsland_SevaultCanyon_EventScript_Obj3::
	trainerbattle_single TRAINER_KANTO_KATELYN, KantoSevenIsland_SevaultCanyon_Text_Obj3_Intro, KantoSevenIsland_SevaultCanyon_Text_Obj3_Defeat
	msgbox KantoSevenIsland_SevaultCanyon_Text_Obj3_After, MSGBOX_AUTOCLOSE
	end

KantoSevenIsland_SevaultCanyon_EventScript_Obj4::
	trainerbattle_single TRAINER_KANTO_LEROY, KantoSevenIsland_SevaultCanyon_Text_Obj4_Intro, KantoSevenIsland_SevaultCanyon_Text_Obj4_Defeat
	msgbox KantoSevenIsland_SevaultCanyon_Text_Obj4_After, MSGBOX_AUTOCLOSE
	end

KantoSevenIsland_SevaultCanyon_EventScript_Obj5::
	trainerbattle_single TRAINER_KANTO_MICHELLE, KantoSevenIsland_SevaultCanyon_Text_Obj5_Intro, KantoSevenIsland_SevaultCanyon_Text_Obj5_Defeat
	msgbox KantoSevenIsland_SevaultCanyon_Text_Obj5_After, MSGBOX_AUTOCLOSE
	end

KantoSevenIsland_SevaultCanyon_EventScript_Obj6::
	trainerbattle_single TRAINER_KANTO_LEX, KantoSevenIsland_SevaultCanyon_Text_Obj6_Intro, KantoSevenIsland_SevaultCanyon_Text_Obj6_Defeat
	msgbox KantoSevenIsland_SevaultCanyon_Text_Obj6_After, MSGBOX_AUTOCLOSE
	end

KantoSevenIsland_SevaultCanyon_EventScript_Obj7::
	trainerbattle_single TRAINER_KANTO_NYA, KantoSevenIsland_SevaultCanyon_Text_Obj7_Intro, KantoSevenIsland_SevaultCanyon_Text_Obj7_Defeat
	msgbox KantoSevenIsland_SevaultCanyon_Text_Obj7_After, MSGBOX_AUTOCLOSE
	end

KantoSevenIsland_SevaultCanyon_EventScript_Obj16::
	finditem ITEM_KINGS_ROCK
	end

KantoSevenIsland_SevaultCanyon_EventScript_Obj17::
	finditem ITEM_MAX_ELIXIR
	end

KantoSevenIsland_SevaultCanyon_EventScript_Obj18::
	finditem ITEM_NUGGET
	end

KantoSevenIsland_SevaultCanyon_EventScript_Obj19::
	msgbox KantoSevenIsland_SevaultCanyon_Text_Obj19, MSGBOX_NPC
	end

KantoSevenIsland_SevaultCanyon_EventScript_Sign1::
	msgbox KantoSevenIsland_SevaultCanyon_Text_Sign1, MSGBOX_SIGN
	end



KantoSevenIsland_SevaultCanyon_Text_Obj0_Intro:
	.string "¡Estoy realmente en forma!$"

KantoSevenIsland_SevaultCanyon_Text_Obj0_Defeat:
	.string "¿Mmm? Aquí hay algo que falla...$"

KantoSevenIsland_SevaultCanyon_Text_Obj0_After:
	.string "Así no puedo presentarme a la TORRE\n"
	.string "DESAFÍO...$"

KantoSevenIsland_SevaultCanyon_Text_Obj1_Intro:
	.string "Da igual que tengas los POKéMON más\n"
	.string "fuertes...\p"
	.string "¡Lo importante es saber cómo tratarlos!$"

KantoSevenIsland_SevaultCanyon_Text_Obj1_Defeat:
	.string "Sabes bien lo que haces...$"

KantoSevenIsland_SevaultCanyon_Text_Obj1_After:
	.string "Hay mucho ENTRENADOR por ahí suelto\n"
	.string "con POKéMON increíbles y sin idea de\l"
	.string "cómo hay que tratarlos.\p"
	.string "Antes de entrenar POKéMON, son los\n"
	.string "propios ENTRENADORES los que deben\l"
	.string "crecer como personas.$"

KantoSevenIsland_SevaultCanyon_Text_Obj2_Intro:
	.string "Yo protejo el medio ambiente y él me\n"
	.string "protege a mí.$"

KantoSevenIsland_SevaultCanyon_Text_Obj2_Defeat:
	.string "¡Buah, eres fuerte! ¿Y a mí quién me\n"
	.string "protege ahora?$"

KantoSevenIsland_SevaultCanyon_Text_Obj2_After:
	.string "Visto desde las estrellas, nuestro\n"
	.string "planeta es un granito de arena.\p"
	.string "Y debemos proteger ese granito de\n"
	.string "arena por el bien de todos.$"

KantoSevenIsland_SevaultCanyon_Text_Obj3_Intro:
	.string "Tienes unos zapatos muy llamativos.$"

KantoSevenIsland_SevaultCanyon_Text_Obj3_Defeat:
	.string "¡Cualquiera diría que eres tan fuerte!\n"
	.string "¡No lo aparentas!$"

KantoSevenIsland_SevaultCanyon_Text_Obj3_After:
	.string "¿Te ha comprado tu mamá esas\n"
	.string "DEPORTIVAS tan chulas?\p"
	.string "¡Debe de adorarte!$"

KantoSevenIsland_SevaultCanyon_Text_Obj4_Intro:
	.string "¡Pareces fuerte! ¡Vamos a luchar, anda!$"

KantoSevenIsland_SevaultCanyon_Text_Obj4_Defeat:
	.string "¡Lo sabía! ¡Sabía que eras increíble!$"

KantoSevenIsland_SevaultCanyon_Text_Obj4_After:
	.string "La forma de luchar que tienes dice\n"
	.string "mucho de ti.\p"
	.string "¡Gracias!$"

KantoSevenIsland_SevaultCanyon_Text_Obj5_Intro:
	.string "He recibido la mejor educación para\n"
	.string "tener la fuerza que tengo.\p"
	.string "¡No pienso perder ante nadie!$"

KantoSevenIsland_SevaultCanyon_Text_Obj5_Defeat:
	.string "Gracias, ya no tengo la presión de\n"
	.string "antes.$"

KantoSevenIsland_SevaultCanyon_Text_Obj5_After:
	.string "La cosa más mínima, me ponía de mal\n"
	.string "humor.\p"
	.string "Ahora, con respirar hondo, se me pasa.$"

KantoSevenIsland_SevaultCanyon_Text_Obj6_Intro:
	.string "LINO: Mi adorada ABA, ¡no hay nadie que\n"
	.string "pueda con nosotros!$"

KantoSevenIsland_SevaultCanyon_Text_Obj6_Defeat:
	.string "LINO: Me parece que he bajado la\n"
	.string "guardia...$"

KantoSevenIsland_SevaultCanyon_Text_Obj6_After:
	.string "LINO: Creo que ha sido una buena\n"
	.string "experiencia para ABA. Gracias.$"

KantoSevenIsland_SevaultCanyon_Text_Obj7_Intro:
	.string "ABA: Me esforzaré mucho para no\n"
	.string "defraudar a mi maestro LINO.$"

KantoSevenIsland_SevaultCanyon_Text_Obj7_Defeat:
	.string "ABA: Oooh... Lo siento...$"

KantoSevenIsland_SevaultCanyon_Text_Obj7_After:
	.string "ABA: Creo que voy a necesitar que LINO\n"
	.string "me tutele y me oriente más...\p"
	.string "LINO, ¿te parece bien?...$"

KantoSevenIsland_SevaultCanyon_Text_Obj19:
	.string "En este cañón entreno cada día.\p"
	.string "Más al sur están las RUINAS SETE. Allí\n"
	.string "viven unos POKéMON con forma de letra.$"

KantoSevenIsland_SevaultCanyon_Text_Sign1:
	.string "CAÑÓN SÉTANO\p"
	.string "HACIA LAS RUINAS SETE$"

