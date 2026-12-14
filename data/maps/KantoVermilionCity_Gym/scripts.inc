@ KantoVermilionCity_Gym: generado por tools/kanto/convert.py a partir de VermilionCity_Gym_Frlg. No editar a mano.
KantoVermilionCity_Gym_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, KantoVermilionCity_Gym_OnLoad
	.byte 0

KantoVermilionCity_Gym_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_BAILY, KantoVermilionCity_Gym_Text_Obj1_Intro, KantoVermilionCity_Gym_Text_Obj1_Defeat
	msgbox KantoVermilionCity_Gym_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoVermilionCity_Gym_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_DWAYNE, KantoVermilionCity_Gym_Text_Obj2_Intro, KantoVermilionCity_Gym_Text_Obj2_Defeat
	msgbox KantoVermilionCity_Gym_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoVermilionCity_Gym_EventScript_Obj3::
	msgbox KantoVermilionCity_Gym_Text_Obj3, MSGBOX_NPC
	end

KantoVermilionCity_Gym_EventScript_Obj4::
	trainerbattle_single TRAINER_KANTO_TUCKER, KantoVermilionCity_Gym_Text_Obj4_Intro, KantoVermilionCity_Gym_Text_Obj4_Defeat
	msgbox KantoVermilionCity_Gym_Text_Obj4_After, MSGBOX_AUTOCLOSE
	end

KantoVermilionCity_Gym_EventScript_Sign0::
	msgbox KantoVermilionCity_Gym_Text_Sign0, MSGBOX_SIGN
	end

KantoVermilionCity_Gym_EventScript_Sign1::
	msgbox KantoVermilionCity_Gym_Text_Sign1, MSGBOX_SIGN
	end

KantoVermilionCity_Gym_OnLoad:
	setmetatile 3, 6, METATILE_VermilionGym_Beam_Node_TopLeft_Off, 1
	setmetatile 4, 6, METATILE_VermilionGym_Beam_Node_TopLeft_Edge_Off, 0
	setmetatile 5, 6, METATILE_VermilionGym_Floor, 0
	setmetatile 6, 6, METATILE_VermilionGym_Beam_Node_TopRight_Edge_Off, 0
	setmetatile 7, 6, METATILE_VermilionGym_Beam_Node_TopRight_Off, 1
	setmetatile 3, 7, METATILE_VermilionGym_Beam_Node_BottomLeft_Off, 1
	setmetatile 4, 7, METATILE_VermilionGym_Beam_Node_BottomLeft_Edge_Off, 0
	setmetatile 5, 7, METATILE_VermilionGym_Floor, 0
	setmetatile 6, 7, METATILE_VermilionGym_Beam_Node_BottomRight_Edge_Off, 0
	setmetatile 7, 7, METATILE_VermilionGym_Beam_Node_BottomRight_Off, 1
	end
KantoVermilionCity_Gym_EventScript_Leader::
	trainerbattle_single TRAINER_KANTO_LT_SURGE, KantoVermilionCity_Gym_Text_LeaderIntro, KantoVermilionCity_Gym_Text_LeaderDefeat, KantoVermilionCity_Gym_EventScript_LeaderDefeated, NO_MUSIC
	goto_if_unset FLAG_KANTO_RECEIVED_EELEKTROSSITE, KantoVermilionCity_Gym_EventScript_LeaderGiveStone
	msgbox KantoVermilionCity_Gym_Text_LeaderPostBattle, MSGBOX_DEFAULT
	release
	end

KantoVermilionCity_Gym_EventScript_LeaderDefeated::
	message KantoVermilionCity_Gym_Text_LeaderReceivedBadge
	waitmessage
	call Common_EventScript_PlayGymBadgeFanfare
	setflag FLAG_KANTO_BADGE03_GET
	msgbox KantoVermilionCity_Gym_Text_LeaderBadgeInfo, MSGBOX_DEFAULT
	goto KantoVermilionCity_Gym_EventScript_LeaderGiveStone
	end

KantoVermilionCity_Gym_EventScript_LeaderGiveStone::
	giveitem ITEM_EELEKTROSSITE
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_KANTO_RECEIVED_EELEKTROSSITE
	msgbox KantoVermilionCity_Gym_Text_LeaderStoneInfo, MSGBOX_DEFAULT
	release
	end


KantoVermilionCity_Gym_Text_Obj1_Intro:
	.string "¡Soy el ingeniero del GIMNASIO! ¡Yo\n"
	.string "diseñé las barreras eléctricas!$"

KantoVermilionCity_Gym_Text_Obj1_Defeat:
	.string "¡Cortocircuito!$"

KantoVermilionCity_Gym_Text_Obj1_After:
	.string "Las barreras están apagadas. SURGE\n"
	.string "quiere combatir cuanto antes.$"

KantoVermilionCity_Gym_Text_Obj2_Intro:
	.string "¡Serví con el TENIENTE en el barco! ¡En\n"
	.string "guardia!$"

KantoVermilionCity_Gym_Text_Obj2_Defeat:
	.string "¡Hundido!$"

KantoVermilionCity_Gym_Text_Obj2_After:
	.string "El TENIENTE es mucho más duro que yo.$"

KantoVermilionCity_Gym_Text_Obj3:
	.string "¡Hola, aspirante! Este GIMNASIO es de\n"
	.string "tipo eléctrico.\p"
	.string "Hoy las barreras están apagadas:\n"
	.string "¡SURGE te espera al fondo!\p"
	.string "Lleva POKéMON de tipo tierra. ¡Y cuidado\n"
	.string "con su MEGA-EELEKTROSS, que no tiene\l"
	.string "debilidades!$"

KantoVermilionCity_Gym_Text_Obj4_Intro:
	.string "Los caballeros combatimos con\n"
	.string "elegancia… ¡y con voltios!$"

KantoVermilionCity_Gym_Text_Obj4_Defeat:
	.string "¡Qué falta de elegancia la mía!$"

KantoVermilionCity_Gym_Text_Obj4_After:
	.string "SURGE tiene un genio terrible, pero es\n"
	.string "un gran líder.$"

KantoVermilionCity_Gym_Text_Sign0:
	.string "GIMNASIO POKéMON de CIUDAD CARMÍN\p"
	.string "LÍDER: TENIENTE SURGE$"

KantoVermilionCity_Gym_Text_Sign1:
	.string "GIMNASIO POKéMON de CIUDAD CARMÍN\p"
	.string "LÍDER: TENIENTE SURGE$"

KantoVermilionCity_Gym_Text_LeaderIntro:
	.string "SURGE: ¡Eh, tú! ¡Recluta! ¿Así que eres\n"
	.string "el CAMPEÓN de HOENN?\p"
	.string "¡En la guerra, los POKéMON eléctricos me\n"
	.string "salvaron la vida!\p"
	.string "¡Y te van a electrocutar igual que a mis\n"
	.string "enemigos!$"

KantoVermilionCity_Gym_Text_LeaderDefeat:
	.string "¡Uaaah! ¡Eres un soldado de verdad!\p"
	.string "Está bien, recluta. Te has ganado la\n"
	.string "MEDALLA TRUENO.$"

KantoVermilionCity_Gym_Text_LeaderReceivedBadge:
	.string "¡{PLAYER} ha recibido la MEDALLA TRUENO\n"
	.string "de manos de el TENIENTE SURGE!$"

KantoVermilionCity_Gym_Text_LeaderBadgeInfo:
	.string "SURGE: ¡Esa MEDALLA demuestra que\n"
	.string "tienes nervios de acero!\p"
	.string "¡Y toma esto! Lo traje de un viaje a\n"
	.string "otra región.$"

KantoVermilionCity_Gym_Text_LeaderStoneInfo:
	.string "SURGE: Es una EELEKTROSSITA.\n"
	.string "¡EELEKTROSS megaevoluciona y no deja\l"
	.string "ni las anguilas!\p"
	.string "El siguiente GIMNASIO está en CIUDAD\n"
	.string "AZULONA. ¡Marcha!$"

KantoVermilionCity_Gym_Text_LeaderPostBattle:
	.string "SURGE: ¡Ja, ja! ¡Hacía años que nadie me\n"
	.string "daba una paliza así!$"

