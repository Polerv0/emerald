@ KantoCinnabarIsland_Gym: generado por tools/kanto/convert.py a partir de CinnabarIsland_Gym_Frlg. No editar a mano.
KantoCinnabarIsland_Gym_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, KantoCinnabarIsland_Gym_OnLoad
	.byte 0

KantoCinnabarIsland_Gym_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_QUINN, KantoCinnabarIsland_Gym_Text_Obj0_Intro, KantoCinnabarIsland_Gym_Text_Obj0_Defeat
	msgbox KantoCinnabarIsland_Gym_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoCinnabarIsland_Gym_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_AVERY, KantoCinnabarIsland_Gym_Text_Obj2_Intro, KantoCinnabarIsland_Gym_Text_Obj2_Defeat
	msgbox KantoCinnabarIsland_Gym_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoCinnabarIsland_Gym_EventScript_Obj3::
	trainerbattle_single TRAINER_KANTO_RAMON, KantoCinnabarIsland_Gym_Text_Obj3_Intro, KantoCinnabarIsland_Gym_Text_Obj3_Defeat
	msgbox KantoCinnabarIsland_Gym_Text_Obj3_After, MSGBOX_AUTOCLOSE
	end

KantoCinnabarIsland_Gym_EventScript_Obj4::
	trainerbattle_single TRAINER_KANTO_DEREK, KantoCinnabarIsland_Gym_Text_Obj4_Intro, KantoCinnabarIsland_Gym_Text_Obj4_Defeat
	msgbox KantoCinnabarIsland_Gym_Text_Obj4_After, MSGBOX_AUTOCLOSE
	end

KantoCinnabarIsland_Gym_EventScript_Obj6::
	trainerbattle_single TRAINER_KANTO_ZAC, KantoCinnabarIsland_Gym_Text_Obj6_Intro, KantoCinnabarIsland_Gym_Text_Obj6_Defeat
	msgbox KantoCinnabarIsland_Gym_Text_Obj6_After, MSGBOX_AUTOCLOSE
	end

KantoCinnabarIsland_Gym_EventScript_Obj8::
	msgbox KantoCinnabarIsland_Gym_Text_Obj8, MSGBOX_NPC
	end

KantoCinnabarIsland_Gym_EventScript_Sign0::
	msgbox KantoCinnabarIsland_Gym_Text_Sign0, MSGBOX_SIGN
	end

KantoCinnabarIsland_Gym_EventScript_Sign1::
	msgbox KantoCinnabarIsland_Gym_Text_Sign1, MSGBOX_SIGN
	end

KantoCinnabarIsland_Gym_EventScript_Sign14::
	msgbox KantoCinnabarIsland_Gym_Text_Sign14, MSGBOX_SIGN
	end

KantoCinnabarIsland_Gym_OnLoad:
	setmetatile 26,  8, METATILE_CinnabarGym_Floor_WallLeftCorner, 0
	setmetatile 27,  8, METATILE_CinnabarGym_Floor_WallRightCorner, 0
	setmetatile 26,  9, METATILE_CinnabarGym_Floor_WallLeftEdge, 0
	setmetatile 27,  9, METATILE_CinnabarGym_Floor_WallRightEdge, 0
	setmetatile 26, 10, METATILE_CinnabarGym_Floor_ShadeFull, 0
	setmetatile 27, 10, METATILE_CinnabarGym_Floor, 0
	setmetatile 28, 10, METATILE_CinnabarGym_Floor_ShadeDiagonal, 0
	setmetatile 17,  8, METATILE_CinnabarGym_Floor_WallLeftCorner, 0
	setmetatile 18,  8, METATILE_CinnabarGym_Floor_WallRightCorner, 0
	setmetatile 17,  9, METATILE_CinnabarGym_Floor_WallLeftEdge, 0
	setmetatile 18,  9, METATILE_CinnabarGym_Floor_WallRightEdge, 0
	setmetatile 17, 10, METATILE_CinnabarGym_Floor_ShadeFull, 0
	setmetatile 18, 10, METATILE_CinnabarGym_Floor, 0
	setmetatile 19, 10, METATILE_CinnabarGym_Floor_ShadeDiagonal, 0
	setmetatile 17, 15, METATILE_CinnabarGym_Floor_WallLeftCorner, 0
	setmetatile 18, 15, METATILE_CinnabarGym_Floor_WallRightCorner, 0
	setmetatile 17, 16, METATILE_CinnabarGym_Floor_WallLeftEdge, 0
	setmetatile 18, 16, METATILE_CinnabarGym_Floor_WallRightEdge, 0
	setmetatile 17, 17, METATILE_CinnabarGym_Floor_ShadeFull, 0
	setmetatile 18, 17, METATILE_CinnabarGym_Floor, 0
	setmetatile 19, 17, METATILE_CinnabarGym_Floor_ShadeDiagonal, 0
	setmetatile 11, 21, METATILE_CinnabarGym_Wall_RetractedBarrier, 1
	setmetatile 11, 22, METATILE_CinnabarGym_Floor_ShadeFull, 0
	setmetatile 11, 23, METATILE_CinnabarGym_Floor, 0
	setmetatile  5, 16, METATILE_CinnabarGym_Floor_WallLeftCorner, 0
	setmetatile  6, 16, METATILE_CinnabarGym_Floor_WallRightCorner, 0
	setmetatile  5, 17, METATILE_CinnabarGym_Floor_WallLeftEdge, 0
	setmetatile  6, 17, METATILE_CinnabarGym_Floor_WallRightEdge, 0
	setmetatile  5, 18, METATILE_CinnabarGym_Floor_ShadeFull, 0
	setmetatile  6, 18, METATILE_CinnabarGym_Floor, 0
	setmetatile  7, 18, METATILE_CinnabarGym_Floor_ShadeDiagonal, 0
	setmetatile  5,  8, METATILE_CinnabarGym_Floor_WallLeftCorner, 0
	setmetatile  6,  8, METATILE_CinnabarGym_Floor_WallRightCorner, 0
	setmetatile  5,  9, METATILE_CinnabarGym_Floor_WallLeftEdge, 0
	setmetatile  6,  9, METATILE_CinnabarGym_Floor_WallRightEdge, 0
	setmetatile  5, 10, METATILE_CinnabarGym_Floor_ShadeFull, 0
	setmetatile  6, 10, METATILE_CinnabarGym_Floor, 0
	setmetatile  7, 10, METATILE_CinnabarGym_Floor_ShadeDiagonal, 0
	end
KantoCinnabarIsland_Gym_EventScript_Leader::
	trainerbattle_single TRAINER_KANTO_BLAINE, KantoCinnabarIsland_Gym_Text_LeaderIntro, KantoCinnabarIsland_Gym_Text_LeaderDefeat, KantoCinnabarIsland_Gym_EventScript_LeaderDefeated, NO_MUSIC
	goto_if_unset FLAG_KANTO_RECEIVED_DELPHOXITE, KantoCinnabarIsland_Gym_EventScript_LeaderGiveStone
	msgbox KantoCinnabarIsland_Gym_Text_LeaderPostBattle, MSGBOX_DEFAULT
	release
	end

KantoCinnabarIsland_Gym_EventScript_LeaderDefeated::
	message KantoCinnabarIsland_Gym_Text_LeaderReceivedBadge
	waitmessage
	call Common_EventScript_PlayGymBadgeFanfare
	setflag FLAG_KANTO_BADGE07_GET
	msgbox KantoCinnabarIsland_Gym_Text_LeaderBadgeInfo, MSGBOX_DEFAULT
	goto KantoCinnabarIsland_Gym_EventScript_LeaderGiveStone
	end

KantoCinnabarIsland_Gym_EventScript_LeaderGiveStone::
	giveitem ITEM_DELPHOXITE
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_KANTO_RECEIVED_DELPHOXITE
	msgbox KantoCinnabarIsland_Gym_Text_LeaderStoneInfo, MSGBOX_DEFAULT
	release
	end


KantoCinnabarIsland_Gym_Text_Obj0_Intro:
	.string "¡Hoy no hay preguntas, pero sí combate!$"

KantoCinnabarIsland_Gym_Text_Obj0_Defeat:
	.string "¡Me he quemado!$"

KantoCinnabarIsland_Gym_Text_Obj0_After:
	.string "BLAINE está al fondo a la izquierda.$"

KantoCinnabarIsland_Gym_Text_Obj2_Intro:
	.string "Estudio la combustión de los POKéMON de\n"
	.string "fuego.$"

KantoCinnabarIsland_Gym_Text_Obj2_Defeat:
	.string "¡Experimento fallido!$"

KantoCinnabarIsland_Gym_Text_Obj2_After:
	.string "Mis cálculos decían que ganaba yo.$"

KantoCinnabarIsland_Gym_Text_Obj3_Intro:
	.string "¡Un solo POKéMON, pero arde como diez!$"

KantoCinnabarIsland_Gym_Text_Obj3_Defeat:
	.string "¡Apagado!$"

KantoCinnabarIsland_Gym_Text_Obj3_After:
	.string "BLAINE tiene POKéMON todavía más\n"
	.string "calientes.$"

KantoCinnabarIsland_Gym_Text_Obj4_Intro:
	.string "¡El fuego lo purifica todo!$"

KantoCinnabarIsland_Gym_Text_Obj4_Defeat:
	.string "¡Me has apagado!$"

KantoCinnabarIsland_Gym_Text_Obj4_After:
	.string "Contra BLAINE, lleva agua. Mucha agua.$"

KantoCinnabarIsland_Gym_Text_Obj6_Intro:
	.string "¡Soy el último antes de BLAINE!$"

KantoCinnabarIsland_Gym_Text_Obj6_Defeat:
	.string "¡Ya no soy nada!$"

KantoCinnabarIsland_Gym_Text_Obj6_After:
	.string "Adelante, BLAINE te espera.$"

KantoCinnabarIsland_Gym_Text_Obj8:
	.string "¡Hola, aspirante! Este GIMNASIO es de\n"
	.string "tipo fuego.\p"
	.string "Normalmente hay que acertar preguntas,\n"
	.string "pero hoy BLAINE ha abierto todas las\l"
	.string "puertas.\p"
	.string "Usa POKéMON de agua, tierra o roca. ¡Y\n"
	.string "cuidado con su MEGA-DELPHOX, que\l"
	.string "levita y es inmune a tierra!$"

KantoCinnabarIsland_Gym_Text_Sign0:
	.string "GIMNASIO POKéMON de ISLA CANELA\p"
	.string "LÍDER: BLAINE$"

KantoCinnabarIsland_Gym_Text_Sign1:
	.string "GIMNASIO POKéMON de ISLA CANELA\p"
	.string "LÍDER: BLAINE$"

KantoCinnabarIsland_Gym_Text_Sign14:
	.string "Es una foto de BLAINE de joven, junto a\n"
	.string "un científico… ¿El SEÑOR FUJI?$"

KantoCinnabarIsland_Gym_Text_LeaderIntro:
	.string "BLAINE: ¡Uooooh! ¡El CAMPEÓN de HOENN\n"
	.string "en mi GIMNASIO!\p"
	.string "Hoy no hay preguntas: las puertas\n"
	.string "están abiertas para ti.\p"
	.string "¡Mis POKéMON de fuego te reducirán a\n"
	.string "cenizas! ¡Espero que hayas traído\l"
	.string "ANTIQUEMAR!$"

KantoCinnabarIsland_Gym_Text_LeaderDefeat:
	.string "¡Me he quemado yo solo!\p"
	.string "Te has ganado la MEDALLA VOLCÁN.$"

KantoCinnabarIsland_Gym_Text_LeaderReceivedBadge:
	.string "¡{PLAYER} ha recibido la MEDALLA VOLCÁN\n"
	.string "de manos de BLAINE!$"

KantoCinnabarIsland_Gym_Text_LeaderBadgeInfo:
	.string "BLAINE: ¡La MEDALLA VOLCÁN arde como\n"
	.string "tu espíritu de combate!\p"
	.string "Y toma esto. Me lo trajo un amigo\n"
	.string "científico de KALOS.$"

KantoCinnabarIsland_Gym_Text_LeaderStoneInfo:
	.string "BLAINE: ¡Es una DELPHOXITA! DELPHOX\n"
	.string "megaevoluciona y sus llamas psíquicas\l"
	.string "no tienen rival.\p"
	.string "Ya solo te queda un GIMNASIO: el de\n"
	.string "CIUDAD VERDE.$"

KantoCinnabarIsland_Gym_Text_LeaderPostBattle:
	.string "BLAINE: ¡Uooh! Hacía años que no\n"
	.string "sentía un combate tan ardiente.\p"
	.string "Vuelve cuando quieras… ¡y trae la\n"
	.string "respuesta a mi próxima adivinanza!$"

