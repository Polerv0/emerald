@ KantoOneIsland_Harbor: generado por tools/kanto/convert.py a partir de OneIsland_Harbor_Frlg. No editar a mano.
KantoOneIsland_Harbor_MapScripts::
	.byte 0


KantoSeagallop_EventScript_FromVermilion::
	lock
	faceplayer
	setvar VAR_0x8004, SEAGALLOP_VERMILION_CITY
	goto KantoSeagallop_EventScript_Ask
	end
KantoSeagallop_EventScript_FromOne::
	lock
	faceplayer
	setvar VAR_0x8004, SEAGALLOP_ONE_ISLAND
	goto KantoSeagallop_EventScript_Ask
	end
KantoSeagallop_EventScript_FromTwo::
	lock
	faceplayer
	setvar VAR_0x8004, SEAGALLOP_TWO_ISLAND
	goto KantoSeagallop_EventScript_Ask
	end
KantoSeagallop_EventScript_FromThree::
	lock
	faceplayer
	setvar VAR_0x8004, SEAGALLOP_THREE_ISLAND
	goto KantoSeagallop_EventScript_Ask
	end
KantoSeagallop_EventScript_FromFour::
	lock
	faceplayer
	setvar VAR_0x8004, SEAGALLOP_FOUR_ISLAND
	goto KantoSeagallop_EventScript_Ask
	end
KantoSeagallop_EventScript_FromFive::
	lock
	faceplayer
	setvar VAR_0x8004, SEAGALLOP_FIVE_ISLAND
	goto KantoSeagallop_EventScript_Ask
	end
KantoSeagallop_EventScript_FromSix::
	lock
	faceplayer
	setvar VAR_0x8004, SEAGALLOP_SIX_ISLAND
	goto KantoSeagallop_EventScript_Ask
	end
KantoSeagallop_EventScript_FromSeven::
	lock
	faceplayer
	setvar VAR_0x8004, SEAGALLOP_SEVEN_ISLAND
	goto KantoSeagallop_EventScript_Ask
	end
KantoSeagallop_EventScript_Ask::
	message KantoSeagallop_Text_Where
	waitmessage
KantoSeagallop_EventScript_Page1::
	setvar VAR_0x8005, 0
	special DrawSeagallopDestinationMenu
	waitstate
	goto KantoSeagallop_EventScript_Chosen
	end

KantoSeagallop_EventScript_Page2::
	setvar VAR_0x8005, 1
	special DrawSeagallopDestinationMenu
	waitstate
	goto KantoSeagallop_EventScript_Chosen
	end

KantoSeagallop_EventScript_Chosen::
	specialvar VAR_0x8006, GetSelectedSeagallopDestination
	goto_if_eq VAR_0x8006, MULTI_B_PRESSED, KantoSeagallop_EventScript_Cancel
	goto_if_ne VAR_0x8006, SEAGALLOP_MORE, KantoSeagallop_EventScript_CheckDest
	goto_if_eq VAR_0x8005, 0, KantoSeagallop_EventScript_Page2
	goto KantoSeagallop_EventScript_Page1
	end

KantoSeagallop_EventScript_CheckDest::
	goto_if_gt VAR_0x8006, SEAGALLOP_SEVEN_ISLAND, KantoSeagallop_EventScript_NotYet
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

KantoSeagallop_EventScript_NotYet::
	msgbox KantoSeagallop_Text_NotYet, MSGBOX_DEFAULT
	release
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

KantoSeagallop_Text_NotYet:
	.string "Lo siento, a esa isla no zarpamos por\n"
	.string "ahora.\p"
	.string "Hay corrientes muy fuertes. ¡Prueba más\n"
	.string "adelante!$"

KantoSeagallop_Text_Cancel:
	.string "¡Cuando quieras zarpar, aquí estaré!$"

