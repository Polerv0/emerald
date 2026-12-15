@ KantoThreeIsland_BerryForest: generado por tools/kanto/convert.py a partir de ThreeIsland_BerryForest_Frlg. No editar a mano.
KantoThreeIsland_BerryForest_MapScripts::
	.byte 0

KantoThreeIsland_BerryForest_EventScript_Obj11::
	finditem ITEM_MAX_ETHER
	end

KantoThreeIsland_BerryForest_EventScript_Obj12::
	finditem ITEM_FULL_HEAL
	end

KantoThreeIsland_BerryForest_EventScript_Obj13::
	finditem ITEM_MAX_ELIXIR
	end

KantoThreeIsland_BerryForest_EventScript_Sign0::
	msgbox KantoThreeIsland_BerryForest_Text_Sign0, MSGBOX_SIGN
	end

KantoThreeIsland_BerryForest_EventScript_Sign1::
	msgbox KantoThreeIsland_BerryForest_Text_Sign1, MSGBOX_SIGN
	end



KantoThreeIsland_BerryForest_Text_Sign0:
	.string "Atención: Presencia de POKéMON\n"
	.string "salvajes devoradores de BAYAS.$"

KantoThreeIsland_BerryForest_Text_Sign1:
	.string "Éste es el BOSQUE BAYA.\p"
	.string "¡Hay que compartir BAYAS con la gente y\n"
	.string "los POKéMON!$"

