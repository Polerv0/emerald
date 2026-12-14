@ KantoRoute12: generado por tools/kanto/convert.py a partir de Route12_Frlg. No editar a mano.
KantoRoute12_MapScripts::
	.byte 0

KantoRoute12_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_NED, KantoRoute12_Text_Obj0_Intro, KantoRoute12_Text_Obj0_Defeat
	msgbox KantoRoute12_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoRoute12_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_HANK, KantoRoute12_Text_Obj2_Intro, KantoRoute12_Text_Obj2_Defeat
	msgbox KantoRoute12_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoRoute12_EventScript_Obj5::
	trainerbattle_single TRAINER_KANTO_LUCA, KantoRoute12_Text_Obj5_Intro, KantoRoute12_Text_Obj5_Defeat
	msgbox KantoRoute12_Text_Obj5_After, MSGBOX_AUTOCLOSE
	end

KantoRoute12_EventScript_Obj6::
	trainerbattle_single TRAINER_KANTO_JUSTIN, KantoRoute12_Text_Obj6_Intro, KantoRoute12_Text_Obj6_Defeat
	msgbox KantoRoute12_Text_Obj6_After, MSGBOX_AUTOCLOSE
	end

KantoRoute12_EventScript_Obj7::
	trainerbattle_single TRAINER_KANTO_ANDREW, KantoRoute12_Text_Obj7_Intro, KantoRoute12_Text_Obj7_Defeat
	msgbox KantoRoute12_Text_Obj7_After, MSGBOX_AUTOCLOSE
	end

KantoRoute12_EventScript_Obj9::
	finditem ITEM_PP_UP
	end

KantoRoute12_EventScript_Obj10::
	finditem ITEM_IRON
	end

KantoRoute12_EventScript_Sign0::
	msgbox KantoRoute12_Text_Sign0, MSGBOX_SIGN
	end

KantoRoute12_EventScript_Sign1::
	msgbox KantoRoute12_Text_Sign1, MSGBOX_SIGN
	end



KantoRoute12_Text_Obj0_Intro:
	.string "¡Pican, pican! ¡Ay, no, eres tú!$"

KantoRoute12_Text_Obj0_Defeat:
	.string "¡Se me ha escapado!$"

KantoRoute12_Text_Obj0_After:
	.string "En este puente se pesca de maravilla.$"

KantoRoute12_Text_Obj2_Intro:
	.string "¡Llevo aquí desde el amanecer!$"

KantoRoute12_Text_Obj2_Defeat:
	.string "¡Ni un pez y encima pierdo!$"

KantoRoute12_Text_Obj2_After:
	.string "Mañana vengo antes.$"

KantoRoute12_Text_Obj5_Intro:
	.string "¡Yeah! ¡Mis POKéMON tienen mucho ritmo!$"

KantoRoute12_Text_Obj5_Defeat:
	.string "¡Me he desafinado!$"

KantoRoute12_Text_Obj5_After:
	.string "Necesito ensayar más.$"

KantoRoute12_Text_Obj6_Intro:
	.string "¡Acampo junto al mar! ¡Combate!$"

KantoRoute12_Text_Obj6_Defeat:
	.string "¡Ola de derrota!$"

KantoRoute12_Text_Obj6_After:
	.string "Sigue al sur y llegarás a la RUTA 13.$"

KantoRoute12_Text_Obj7_Intro:
	.string "¡He pescado un GYARADOS enorme!\n"
	.string "¿Quieres verlo?$"

KantoRoute12_Text_Obj7_Defeat:
	.string "¡Qué mordisco!$"

KantoRoute12_Text_Obj7_After:
	.string "Hay que tener paciencia para pescar… y\n"
	.string "para combatir.$"

KantoRoute12_Text_Sign0:
	.string "RUTA 12\p"
	.string "Al norte, PUEBLO LAVANDA.$"

KantoRoute12_Text_Sign1:
	.string "ZONA DE PESCA\p"
	.string "Pesca deportiva todo el año.$"

