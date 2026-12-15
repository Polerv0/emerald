@ KantoSevenIsland_Mart: generado por tools/kanto/convert.py a partir de SevenIsland_Mart_Frlg. No editar a mano.
KantoSevenIsland_Mart_MapScripts::
	.byte 0

KantoSevenIsland_Mart_EventScript_Obj0::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart KantoSevenIsland_Mart_Pokemart0
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

KantoSevenIsland_Mart_EventScript_Obj1::
	msgbox KantoSevenIsland_Mart_Text_Obj1, MSGBOX_NPC
	end

KantoSevenIsland_Mart_EventScript_Obj2::
	msgbox KantoSevenIsland_Mart_Text_Obj2, MSGBOX_NPC
	end

KantoSevenIsland_Mart_EventScript_Obj3::
	msgbox KantoSevenIsland_Mart_Text_Obj3, MSGBOX_NPC
	end


	.align 2
KantoSevenIsland_Mart_Pokemart0:
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_QUICK_BALL
	.2byte ITEM_DUSK_BALL
	.2byte ITEM_MAX_POTION
	.2byte ITEM_FULL_RESTORE
	.2byte ITEM_MAX_REVIVE
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_MAX_REPEL
	.2byte ITEM_ESCAPE_ROPE
	pokemartlistend

KantoSevenIsland_Mart_Text_Obj1:
	.string "Los POKéMON tienen su propia\n"
	.string "personalidad, como cualquiera.\p"
	.string "Mi PIKACHU, por ejemplo, tiene una\n"
	.string "naturaleza ACTIVA, y realmente no para.$"

KantoSevenIsland_Mart_Text_Obj2:
	.string "Tengo que pescar en ISLA SÉTIMA.\p"
	.string "Es la que me falta para completar mi\n"
	.string "ruta por ARCHI7.\p"
	.string "Pero antes, voy a hacerme con unas\n"
	.string "cuantas POKé BALLS.$"

KantoSevenIsland_Mart_Text_Obj3:
	.string "Bueno, ya lo tengo todo para explorar\n"
	.string "las RUINAS.$"

