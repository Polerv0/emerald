@ KantoRoute10: generado por tools/kanto/convert.py a partir de Route10_Frlg. No editar a mano.
KantoRoute10_MapScripts::
	.byte 0

KantoRoute10_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_CAROL, KantoRoute10_Text_Obj0_Intro, KantoRoute10_Text_Obj0_Defeat
	msgbox KantoRoute10_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoRoute10_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_CLARK, KantoRoute10_Text_Obj1_Intro, KantoRoute10_Text_Obj1_Defeat
	msgbox KantoRoute10_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoRoute10_EventScript_Obj3::
	trainerbattle_single TRAINER_KANTO_TRENT, KantoRoute10_Text_Obj3_Intro, KantoRoute10_Text_Obj3_Defeat
	msgbox KantoRoute10_Text_Obj3_After, MSGBOX_AUTOCLOSE
	end

KantoRoute10_EventScript_Obj4::
	trainerbattle_single TRAINER_KANTO_MARK, KantoRoute10_Text_Obj4_Intro, KantoRoute10_Text_Obj4_Defeat
	msgbox KantoRoute10_Text_Obj4_After, MSGBOX_AUTOCLOSE
	end

KantoRoute10_EventScript_Sign0::
	msgbox KantoRoute10_Text_Sign0, MSGBOX_SIGN
	end

KantoRoute10_EventScript_Sign1::
	msgbox KantoRoute10_Text_Sign1, MSGBOX_SIGN
	end

KantoRoute10_EventScript_Sign2::
	msgbox KantoRoute10_Text_Sign2, MSGBOX_SIGN
	end



KantoRoute10_Text_Obj0_Intro:
	.string "¡Por fin he salido del túnel! ¡Me apetece\n"
	.string "combatir!$"

KantoRoute10_Text_Obj0_Defeat:
	.string "¡Vuelvo al túnel!$"

KantoRoute10_Text_Obj0_After:
	.string "PUEBLO LAVANDA está al sur.$"

KantoRoute10_Text_Obj1_Intro:
	.string "¡En el TÚNEL ROCA hay POKéMON\n"
	.string "durísimos!$"

KantoRoute10_Text_Obj1_Defeat:
	.string "¡Qué dureza la tuya!$"

KantoRoute10_Text_Obj1_After:
	.string "Tú no necesitas ayuda para cruzarlo.$"

KantoRoute10_Text_Obj3_Intro:
	.string "¡Mis POKéMON roca son los más duros de\n"
	.string "KANTO!$"

KantoRoute10_Text_Obj3_Defeat:
	.string "¡Pulverizados!$"

KantoRoute10_Text_Obj3_After:
	.string "Necesito entrenar en el túnel.$"

KantoRoute10_Text_Obj4_Intro:
	.string "¡Colecciono POKéMON raros! ¡Mira, mira!$"

KantoRoute10_Text_Obj4_Defeat:
	.string "¡Mis POKéMON raros!$"

KantoRoute10_Text_Obj4_After:
	.string "Tus POKéMON son más raros que los míos.$"

KantoRoute10_Text_Sign0:
	.string "TÚNEL ROCA\p"
	.string "Entrada sur.$"

KantoRoute10_Text_Sign1:
	.string "CENTRAL DE ENERGÍA\p"
	.string "Cerrada al público.$"

KantoRoute10_Text_Sign2:
	.string "TÚNEL ROCA\p"
	.string "Entrada norte.$"

