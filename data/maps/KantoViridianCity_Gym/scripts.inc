@ KantoViridianCity_Gym: generado por tools/kanto/convert.py a partir de ViridianCity_Gym_Frlg. No editar a mano.
KantoViridianCity_Gym_MapScripts::
	.byte 0

KantoViridianCity_Gym_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_TAKASHI, KantoViridianCity_Gym_Text_Obj0_Intro, KantoViridianCity_Gym_Text_Obj0_Defeat
	msgbox KantoViridianCity_Gym_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoViridianCity_Gym_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_YUJI, KantoViridianCity_Gym_Text_Obj1_Intro, KantoViridianCity_Gym_Text_Obj1_Defeat
	msgbox KantoViridianCity_Gym_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoViridianCity_Gym_EventScript_Obj3::
	trainerbattle_single TRAINER_KANTO_JASON, KantoViridianCity_Gym_Text_Obj3_Intro, KantoViridianCity_Gym_Text_Obj3_Defeat
	msgbox KantoViridianCity_Gym_Text_Obj3_After, MSGBOX_AUTOCLOSE
	end

KantoViridianCity_Gym_EventScript_Obj5::
	trainerbattle_single TRAINER_KANTO_KIYO, KantoViridianCity_Gym_Text_Obj5_Intro, KantoViridianCity_Gym_Text_Obj5_Defeat
	msgbox KantoViridianCity_Gym_Text_Obj5_After, MSGBOX_AUTOCLOSE
	end

KantoViridianCity_Gym_EventScript_Obj8::
	trainerbattle_single TRAINER_KANTO_WARREN, KantoViridianCity_Gym_Text_Obj8_Intro, KantoViridianCity_Gym_Text_Obj8_Defeat
	msgbox KantoViridianCity_Gym_Text_Obj8_After, MSGBOX_AUTOCLOSE
	end

KantoViridianCity_Gym_EventScript_Obj9::
	msgbox KantoViridianCity_Gym_Text_Obj9, MSGBOX_NPC
	end

KantoViridianCity_Gym_EventScript_Sign0::
	msgbox KantoViridianCity_Gym_Text_Sign0, MSGBOX_SIGN
	end

KantoViridianCity_Gym_EventScript_Sign1::
	msgbox KantoViridianCity_Gym_Text_Sign1, MSGBOX_SIGN
	end

KantoViridianCity_Gym_EventScript_Leader::
	trainerbattle_single TRAINER_KANTO_GIOVANNI, KantoViridianCity_Gym_Text_LeaderIntro, KantoViridianCity_Gym_Text_LeaderDefeat, KantoViridianCity_Gym_EventScript_LeaderDefeated, NO_MUSIC
	goto_if_unset FLAG_KANTO_RECEIVED_KANGASKHANITE, KantoViridianCity_Gym_EventScript_LeaderGiveStone
	msgbox KantoViridianCity_Gym_Text_LeaderPostBattle, MSGBOX_DEFAULT
	release
	end

KantoViridianCity_Gym_EventScript_LeaderDefeated::
	message KantoViridianCity_Gym_Text_LeaderReceivedBadge
	waitmessage
	call Common_EventScript_PlayGymBadgeFanfare
	setflag FLAG_KANTO_BADGE08_GET
	msgbox KantoViridianCity_Gym_Text_LeaderBadgeInfo, MSGBOX_DEFAULT
	goto KantoViridianCity_Gym_EventScript_LeaderGiveStone
	end

KantoViridianCity_Gym_EventScript_LeaderGiveStone::
	giveitem ITEM_KANGASKHANITE
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_KANTO_RECEIVED_KANGASKHANITE
	msgbox KantoViridianCity_Gym_Text_LeaderStoneInfo, MSGBOX_DEFAULT
	release
	end


KantoViridianCity_Gym_Text_Obj0_Intro:
	.string "¡El karate es fuerza y disciplina!$"

KantoViridianCity_Gym_Text_Obj0_Defeat:
	.string "¡Mi disciplina ha fallado!$"

KantoViridianCity_Gym_Text_Obj0_After:
	.string "GIOVANNI está al fondo, al otro lado de\n"
	.string "las flechas.$"

KantoViridianCity_Gym_Text_Obj1_Intro:
	.string "¡Los POKéMON de tierra no temen a nada!$"

KantoViridianCity_Gym_Text_Obj1_Defeat:
	.string "¡Me has enterrado!$"

KantoViridianCity_Gym_Text_Obj1_After:
	.string "Las flechas del suelo te mueven solas.\n"
	.string "¡Cuidado!$"

KantoViridianCity_Gym_Text_Obj3_Intro:
	.string "¡Mi único POKéMON es un coloso!$"

KantoViridianCity_Gym_Text_Obj3_Defeat:
	.string "¡Ha caído el coloso!$"

KantoViridianCity_Gym_Text_Obj3_After:
	.string "GIOVANNI tiene POKéMON todavía más\n"
	.string "grandes.$"

KantoViridianCity_Gym_Text_Obj5_Intro:
	.string "¡Entreno con GIOVANNI todas las\n"
	.string "mañanas!$"

KantoViridianCity_Gym_Text_Obj5_Defeat:
	.string "¡Puñetazo fallido!$"

KantoViridianCity_Gym_Text_Obj5_After:
	.string "GIOVANNI es mucho más duro que yo.$"

KantoViridianCity_Gym_Text_Obj8_Intro:
	.string "Soy el último antes del jefe. ¡No\n"
	.string "pasarás!$"

KantoViridianCity_Gym_Text_Obj8_Defeat:
	.string "¡Has pasado!$"

KantoViridianCity_Gym_Text_Obj8_After:
	.string "Ve con cuidado. GIOVANNI no tiene\n"
	.string "piedad.$"

KantoViridianCity_Gym_Text_Obj9:
	.string "¡Hola, aspirante! Este es el último\n"
	.string "GIMNASIO de KANTO, de tipo tierra.\p"
	.string "Las flechas del suelo te arrastran:\n"
	.string "busca el camino hacia el fondo.\p"
	.string "Usa POKéMON de agua, planta o hielo. ¡Y\n"
	.string "cuidado con su MEGA-KANGASKHAN, que\l"
	.string "golpea dos veces!$"

KantoViridianCity_Gym_Text_Sign0:
	.string "GIMNASIO POKéMON de CIUDAD VERDE\p"
	.string "LÍDER: GIOVANNI$"

KantoViridianCity_Gym_Text_Sign1:
	.string "GIMNASIO POKéMON de CIUDAD VERDE\p"
	.string "LÍDER: GIOVANNI$"

KantoViridianCity_Gym_Text_LeaderIntro:
	.string "GIOVANNI: Vaya, vaya… El CAMPEÓN de\n"
	.string "HOENN.\p"
	.string "Dejé el TEAM ROCKET hace años para\n"
	.string "volver a empezar.\p"
	.string "Este GIMNASIO es lo único que me queda.\p"
	.string "Muéstrame si eres digno de la última\n"
	.string "MEDALLA de KANTO.$"

KantoViridianCity_Gym_Text_LeaderDefeat:
	.string "¡Ja! Ha sido un combate excelente.\p"
	.string "Toma la MEDALLA TIERRA. Te la has\n"
	.string "ganado.$"

KantoViridianCity_Gym_Text_LeaderReceivedBadge:
	.string "¡{PLAYER} ha recibido la MEDALLA TIERRA\n"
	.string "de manos de GIOVANNI!$"

KantoViridianCity_Gym_Text_LeaderBadgeInfo:
	.string "GIOVANNI: Con las ocho MEDALLAS de\n"
	.string "KANTO, los guardias de la RUTA 22 te\l"
	.string "dejarán pasar a la MESETA AÑIL.\p"
	.string "Y llévate esto. Ya no lo necesito.$"

KantoViridianCity_Gym_Text_LeaderStoneInfo:
	.string "GIOVANNI: Es una KANGASKHANITA.\n"
	.string "KANGASKHAN megaevoluciona y la cría\l"
	.string "combate junto a su madre.\p"
	.string "Ve a la LIGA POKéMON. El CAMPEÓN ADRIAN\n"
	.string "te espera.$"

KantoViridianCity_Gym_Text_LeaderPostBattle:
	.string "GIOVANNI: Volveré a entrenar en\n"
	.string "soledad.\p"
	.string "Algún día volveremos a vernos, CAMPEÓN.$"

