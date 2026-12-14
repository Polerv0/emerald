@ KantoRoute21_South: generado por tools/kanto/convert.py a partir de Route21_South_Frlg. No editar a mano.
KantoRoute21_South_MapScripts::
	.byte 0

KantoRoute21_South_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_NOLAN, KantoRoute21_South_Text_Obj1_Intro, KantoRoute21_South_Text_Obj1_Defeat
	msgbox KantoRoute21_South_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoRoute21_South_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_JACK, KantoRoute21_South_Text_Obj2_Intro, KantoRoute21_South_Text_Obj2_Defeat
	msgbox KantoRoute21_South_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoRoute21_South_EventScript_Obj4::
	trainerbattle_single TRAINER_KANTO_ROLAND, KantoRoute21_South_Text_Obj4_Intro, KantoRoute21_South_Text_Obj4_Defeat
	msgbox KantoRoute21_South_Text_Obj4_After, MSGBOX_AUTOCLOSE
	end



KantoRoute21_South_Text_Obj1_Intro:
	.string "¡Pesco junto a ISLA CANELA desde hace\n"
	.string "treinta años!$"

KantoRoute21_South_Text_Obj1_Defeat:
	.string "¡Treinta años para esto!$"

KantoRoute21_South_Text_Obj1_After:
	.string "Los peces de aquí pican mucho.$"

KantoRoute21_South_Text_Obj2_Intro:
	.string "¡Soy el mejor nadador de la RUTA 21!$"

KantoRoute21_South_Text_Obj2_Defeat:
	.string "¡Ya no lo soy!$"

KantoRoute21_South_Text_Obj2_After:
	.string "Sigue al norte para llegar a PUEBLO\n"
	.string "PALETA.$"

KantoRoute21_South_Text_Obj4_Intro:
	.string "¡Combatamos en el agua!$"

KantoRoute21_South_Text_Obj4_Defeat:
	.string "¡Me he quedado sin fuerzas!$"

KantoRoute21_South_Text_Obj4_After:
	.string "ISLA CANELA está justo al sur.$"

