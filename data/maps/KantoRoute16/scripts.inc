@ KantoRoute16: generado por tools/kanto/convert.py a partir de Route16_Frlg. No editar a mano.
KantoRoute16_MapScripts::
	.byte 0

KantoRoute16_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_LAO, KantoRoute16_Text_Obj0_Intro, KantoRoute16_Text_Obj0_Defeat
	msgbox KantoRoute16_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoRoute16_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_KOJI, KantoRoute16_Text_Obj1_Intro, KantoRoute16_Text_Obj1_Defeat
	msgbox KantoRoute16_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoRoute16_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_LUKE, KantoRoute16_Text_Obj2_Intro, KantoRoute16_Text_Obj2_Defeat
	msgbox KantoRoute16_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoRoute16_EventScript_Obj3::
	trainerbattle_single TRAINER_KANTO_RUBEN, KantoRoute16_Text_Obj3_Intro, KantoRoute16_Text_Obj3_Defeat
	msgbox KantoRoute16_Text_Obj3_After, MSGBOX_AUTOCLOSE
	end

KantoRoute16_EventScript_Obj4::
	trainerbattle_single TRAINER_KANTO_HIDEO, KantoRoute16_Text_Obj4_Intro, KantoRoute16_Text_Obj4_Defeat
	msgbox KantoRoute16_Text_Obj4_After, MSGBOX_AUTOCLOSE
	end

KantoRoute16_EventScript_Obj5::
	trainerbattle_single TRAINER_KANTO_CAMRON, KantoRoute16_Text_Obj5_Intro, KantoRoute16_Text_Obj5_Defeat
	msgbox KantoRoute16_Text_Obj5_After, MSGBOX_AUTOCLOSE
	end

KantoRoute16_EventScript_Obj7::
	msgbox KantoRoute16_Text_Obj7, MSGBOX_NPC
	end

KantoRoute16_EventScript_Obj8::
	trainerbattle_single TRAINER_KANTO_LEA_JED, KantoRoute16_Text_Obj8_Intro, KantoRoute16_Text_Obj8_Defeat
	msgbox KantoRoute16_Text_Obj8_After, MSGBOX_AUTOCLOSE
	end

KantoRoute16_EventScript_Sign0::
	msgbox KantoRoute16_Text_Sign0, MSGBOX_SIGN
	end

KantoRoute16_EventScript_Sign1::
	msgbox KantoRoute16_Text_Sign1, MSGBOX_SIGN
	end

KantoRoute16_EventScript_Snorlax::
	lock
	faceplayer
	msgbox KantoRoute16_Text_SnorlaxSleeping, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, KantoRoute16_EventScript_SnorlaxEnd
	msgbox KantoRoute16_Text_SnorlaxWakes, MSGBOX_DEFAULT
	closemessage
	setwildbattle SPECIES_SNORLAX, 65
	waitse
	playmoncry SPECIES_SNORLAX, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	dowildbattle
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_RAN, KantoRoute16_EventScript_SnorlaxRan
	goto_if_eq VAR_RESULT, B_OUTCOME_PLAYER_TELEPORTED, KantoRoute16_EventScript_SnorlaxRan
	setflag FLAG_KANTO_ROUTE16_SNORLAX
	fadescreenswapbuffers FADE_TO_BLACK
	removeobject LOCALID_KANTO_ROUTE16_SNORLAX
	fadescreenswapbuffers FADE_FROM_BLACK
	release
	end

KantoRoute16_EventScript_SnorlaxRan::
	msgbox KantoRoute16_Text_SnorlaxBackToSleep, MSGBOX_DEFAULT
KantoRoute16_EventScript_SnorlaxEnd::
	release
	end


KantoRoute16_Text_Obj0_Intro:
	.string "¿Qué quieres?$"

KantoRoute16_Text_Obj0_Defeat:
	.string "¡No te atrevas a reírte!$"

KantoRoute16_Text_Obj0_After:
	.string "Nos gusta correr por aquí. ¿Y a ti?$"

KantoRoute16_Text_Obj1_Intro:
	.string "¡Bonita BICI! ¡Dámela!$"

KantoRoute16_Text_Obj1_Defeat:
	.string "¡Fuera de combate!$"

KantoRoute16_Text_Obj1_After:
	.string "¡Olvídalo, nadie necesita tu BICI!$"

KantoRoute16_Text_Obj2_Intro:
	.string "¡Baja de ahí y lucha, enclenque!$"

KantoRoute16_Text_Obj2_Defeat:
	.string "¡Eres lo peor!$"

KantoRoute16_Text_Obj2_After:
	.string "¡Odio perder! ¡No te acerques a mí!$"

KantoRoute16_Text_Obj3_Intro:
	.string "¡Eh, vamos a echar el rato!$"

KantoRoute16_Text_Obj3_Defeat:
	.string "¡No me fastidies!$"

KantoRoute16_Text_Obj3_After:
	.string "Yo me parto tomándole el pelo a la gente\n"
	.string "con mis POKéMON.\p"
	.string "¡Son los mejores para asustar a la\n"
	.string "gente y, además, muerden!$"

KantoRoute16_Text_Obj4_Intro:
	.string "¡Oye! ¡Me has dado!$"

KantoRoute16_Text_Obj4_Defeat:
	.string "¡Qué golpe!$"

KantoRoute16_Text_Obj4_After:
	.string "Te guste o no, de aquí no nos va a echar\n"
	.string "nadie.\p"
	.string "A FUCSIA puedes llegar también desde\n"
	.string "CARMÍN, por la costa.$"

KantoRoute16_Text_Obj5_Intro:
	.string "¡Tengo hambre y no estoy de humor!$"

KantoRoute16_Text_Obj5_Defeat:
	.string "¡Mal, mal, muy mal!$"

KantoRoute16_Text_Obj5_After:
	.string "¡Me gustan mis fuertes POKéMON! ¡Son\n"
	.string "tremendos contra mis enemigos!$"

KantoRoute16_Text_Obj7:
	.string "LIZ: Lo siento, pero no hay nadie como\n"
	.string "JOEL.\p"
	.string "Si quieres combatir, habla con él.$"

KantoRoute16_Text_Obj8_Intro:
	.string "JOEL: Nuestro amor no conoce límites.\p"
	.string "Estamos enamorados y no lo ocultamos.$"

KantoRoute16_Text_Obj8_Defeat:
	.string "JOEL: ¡He perdido, pero no en el amor!$"

KantoRoute16_Text_Obj8_After:
	.string "JOEL: ¡Oye, LIZ, no te quedes embobada\n"
	.string "conmigo!$"

KantoRoute16_Text_Sign0:
	.string "RUTA 16\p"
	.string "CIUDAD AZULONA - CIUDAD FUCSIA$"

KantoRoute16_Text_Sign1:
	.string "CAMINO DE BICIS\p"
	.string "¡Buen descenso!$"

KantoRoute16_Text_SnorlaxSleeping:
	.string "Un SNORLAX duerme profundamente en\n"
	.string "mitad del camino.\p"
	.string "¿Quieres despertarlo?$"

KantoRoute16_Text_SnorlaxWakes:
	.string "¡SNORLAX se ha despertado!\p"
	.string "¡Y está de muy mal humor!$"

KantoRoute16_Text_SnorlaxBackToSleep:
	.string "SNORLAX ha vuelto a quedarse dormido…$"

