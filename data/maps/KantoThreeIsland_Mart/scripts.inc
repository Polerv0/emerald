@ KantoThreeIsland_Mart: generado por tools/kanto/convert.py a partir de ThreeIsland_Mart_Frlg. No editar a mano.
KantoThreeIsland_Mart_MapScripts::
	.byte 0

KantoThreeIsland_Mart_EventScript_Obj0::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart KantoThreeIsland_Mart_Pokemart0
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

KantoThreeIsland_Mart_EventScript_Obj1::
	msgbox KantoThreeIsland_Mart_Text_Obj1, MSGBOX_NPC
	end

KantoThreeIsland_Mart_EventScript_Obj2::
	msgbox KantoThreeIsland_Mart_Text_Obj2, MSGBOX_NPC
	end

KantoThreeIsland_Mart_EventScript_Obj3::
	msgbox KantoThreeIsland_Mart_Text_Obj3, MSGBOX_NPC
	end


	.align 2
KantoThreeIsland_Mart_Pokemart0:
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_NEST_BALL
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_MAX_POTION
	.2byte ITEM_FULL_RESTORE
	.2byte ITEM_REVIVE
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_MAX_REPEL
	.2byte ITEM_ESCAPE_ROPE
	pokemartlistend

KantoThreeIsland_Mart_Text_Obj1:
	.string "¿De verdad?\p"
	.string "¿Seguro que el CENTRO COMERCIAL de\n"
	.string "AZULONA es mucho mayor que esta\l"
	.string "tienda?$"

KantoThreeIsland_Mart_Text_Obj2:
	.string "A veces compro medicinas aquí.\p"
	.string "Pero hay mucha gente que cura a los\n"
	.string "POKéMON con BAYAS del BOSQUE BAYA.\p"
	.string "Hombre, yo lo entiendo; las BAYAS son\n"
	.string "gratis y nunca se acaban.$"

KantoThreeIsland_Mart_Text_Obj3:
	.string "Los MOTORISTAS han estado a punto de\n"
	.string "destrozar la TIENDA POKéMON.\p"
	.string "¡A ver si alguien les para los pies!$"

