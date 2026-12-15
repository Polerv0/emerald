@ KantoOneIsland_Harbor: generado por tools/kanto/convert.py a partir de OneIsland_Harbor_Frlg. No editar a mano.
KantoOneIsland_Harbor_MapScripts::
	.byte 0


KantoSeagallop_EventScript_FromVermilion::
	lock
	faceplayer
	message KantoSeagallop_Text_Where
	waitmessage
	setvar VAR_0x8004, SEAGALLOP_VERMILION_CITY
	multichoice 19, 5, MULTI_SEAGALLOP_123, FALSE
	switch VAR_RESULT
	case 0, KantoSeagallop_EventScript_ToOne
	case 1, KantoSeagallop_EventScript_ToTwo
	case 2, KantoSeagallop_EventScript_ToThree
	goto KantoSeagallop_EventScript_Cancel
	end
KantoSeagallop_EventScript_FromOne::
	lock
	faceplayer
	message KantoSeagallop_Text_Where
	waitmessage
	setvar VAR_0x8004, SEAGALLOP_ONE_ISLAND
	multichoice 19, 5, MULTI_SEAGALLOP_V23, FALSE
	switch VAR_RESULT
	case 0, KantoSeagallop_EventScript_ToVermilion
	case 1, KantoSeagallop_EventScript_ToTwo
	case 2, KantoSeagallop_EventScript_ToThree
	goto KantoSeagallop_EventScript_Cancel
	end
KantoSeagallop_EventScript_FromTwo::
	lock
	faceplayer
	message KantoSeagallop_Text_Where
	waitmessage
	setvar VAR_0x8004, SEAGALLOP_TWO_ISLAND
	multichoice 19, 5, MULTI_SEAGALLOP_V13, FALSE
	switch VAR_RESULT
	case 0, KantoSeagallop_EventScript_ToVermilion
	case 1, KantoSeagallop_EventScript_ToOne
	case 2, KantoSeagallop_EventScript_ToThree
	goto KantoSeagallop_EventScript_Cancel
	end
KantoSeagallop_EventScript_FromThree::
	lock
	faceplayer
	message KantoSeagallop_Text_Where
	waitmessage
	setvar VAR_0x8004, SEAGALLOP_THREE_ISLAND
	multichoice 19, 5, MULTI_SEAGALLOP_V12, FALSE
	switch VAR_RESULT
	case 0, KantoSeagallop_EventScript_ToVermilion
	case 1, KantoSeagallop_EventScript_ToOne
	case 2, KantoSeagallop_EventScript_ToTwo
	goto KantoSeagallop_EventScript_Cancel
	end
KantoSeagallop_EventScript_ToVermilion::
	setvar VAR_0x8006, SEAGALLOP_VERMILION_CITY
	goto KantoSeagallop_EventScript_Sail
	end
KantoSeagallop_EventScript_ToOne::
	setvar VAR_0x8006, SEAGALLOP_ONE_ISLAND
	goto KantoSeagallop_EventScript_Sail
	end
KantoSeagallop_EventScript_ToTwo::
	setvar VAR_0x8006, SEAGALLOP_TWO_ISLAND
	goto KantoSeagallop_EventScript_Sail
	end
KantoSeagallop_EventScript_ToThree::
	setvar VAR_0x8006, SEAGALLOP_THREE_ISLAND
	goto KantoSeagallop_EventScript_Sail
	end
KantoSeagallop_EventScript_Sail::
	specialvar VAR_RESULT, GetSeagallopNumber
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox KantoSeagallop_Text_AllAboard, MSGBOX_DEFAULT
	closemessage
	delay 20
	fadescreen FADE_TO_BLACK
	special DoSeagallopFerryScene
	waitstate
	end

KantoSeagallop_EventScript_Cancel::
	msgbox KantoSeagallop_Text_Cancel, MSGBOX_DEFAULT
	release
	end


KantoSeagallop_Text_Where:
	.string "¡Hola, caracola! ¿Adónde vamos?$"

KantoSeagallop_Text_AllAboard:
	.string "¡Muy bien!\p"
	.string "¡Todos a bordo del SURCAMAR VELOCE\n"
	.string "{STR_VAR_1}!$"

KantoSeagallop_Text_Cancel:
	.string "¡Cuando quieras zarpar, aquí estaré!$"

