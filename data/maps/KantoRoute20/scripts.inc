@ KantoRoute20: generado por tools/kanto/convert.py a partir de Route20_Frlg. No editar a mano.
KantoRoute20_MapScripts::
	.byte 0

KantoRoute20_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_MELISSA, KantoRoute20_Text_Obj0_Intro, KantoRoute20_Text_Obj0_Defeat
	msgbox KantoRoute20_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoRoute20_EventScript_Obj4::
	trainerbattle_single TRAINER_KANTO_DEAN, KantoRoute20_Text_Obj4_Intro, KantoRoute20_Text_Obj4_Defeat
	msgbox KantoRoute20_Text_Obj4_After, MSGBOX_AUTOCLOSE
	end

KantoRoute20_EventScript_Obj6::
	trainerbattle_single TRAINER_KANTO_BARRY, KantoRoute20_Text_Obj6_Intro, KantoRoute20_Text_Obj6_Defeat
	msgbox KantoRoute20_Text_Obj6_After, MSGBOX_AUTOCLOSE
	end

KantoRoute20_EventScript_Obj9::
	trainerbattle_single TRAINER_KANTO_TIFFANY, KantoRoute20_Text_Obj9_Intro, KantoRoute20_Text_Obj9_Defeat
	msgbox KantoRoute20_Text_Obj9_After, MSGBOX_AUTOCLOSE
	end

KantoRoute20_EventScript_Sign0::
	msgbox KantoRoute20_Text_Sign0, MSGBOX_SIGN
	end

KantoRoute20_EventScript_Sign1::
	msgbox KantoRoute20_Text_Sign1, MSGBOX_SIGN
	end



KantoRoute20_Text_Obj0_Intro:
	.string "¡Ya casi llegas a ISLA CANELA!$"

KantoRoute20_Text_Obj0_Defeat:
	.string "¡Me hundo!$"

KantoRoute20_Text_Obj0_After:
	.string "En ISLA CANELA hay un volcán.$"

KantoRoute20_Text_Obj4_Intro:
	.string "¡Mis POKéMON de agua son imbatibles en\n"
	.string "el mar!$"

KantoRoute20_Text_Obj4_Defeat:
	.string "¡Hundidos!$"

KantoRoute20_Text_Obj4_After:
	.string "Pues sí que eran batibles.$"

KantoRoute20_Text_Obj6_Intro:
	.string "¡Llevo tres horas nadando! ¡Combate!$"

KantoRoute20_Text_Obj6_Defeat:
	.string "¡Ya no puedo más!$"

KantoRoute20_Text_Obj6_After:
	.string "Me voy a flotar un rato.$"

KantoRoute20_Text_Obj9_Intro:
	.string "¡Las ISLAS ESPUMA están heladas por\n"
	.string "dentro!$"

KantoRoute20_Text_Obj9_Defeat:
	.string "¡Brrr!$"

KantoRoute20_Text_Obj9_After:
	.string "Dicen que allí vive un pájaro legendario\n"
	.string "de hielo.$"

KantoRoute20_Text_Sign0:
	.string "ISLAS ESPUMA\p"
	.string "Cerradas por desprendimientos.$"

KantoRoute20_Text_Sign1:
	.string "ISLAS ESPUMA\p"
	.string "Cerradas por desprendimientos.$"

