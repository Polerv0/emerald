@ KantoFourIsland_Mart: generado por tools/kanto/convert.py a partir de FourIsland_Mart_Frlg. No editar a mano.
KantoFourIsland_Mart_MapScripts::
	.byte 0

KantoFourIsland_Mart_EventScript_Obj0::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart KantoFourIsland_Mart_Pokemart0
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

KantoFourIsland_Mart_EventScript_Obj1::
	msgbox KantoFourIsland_Mart_Text_Obj1, MSGBOX_NPC
	end

KantoFourIsland_Mart_EventScript_Obj2::
	msgbox KantoFourIsland_Mart_Text_Obj2, MSGBOX_NPC
	end


	.align 2
KantoFourIsland_Mart_Pokemart0:
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_DUSK_BALL
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_MAX_POTION
	.2byte ITEM_FULL_RESTORE
	.2byte ITEM_REVIVE
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_ICE_HEAL
	.2byte ITEM_MAX_REPEL
	.2byte ITEM_ESCAPE_ROPE
	pokemartlistend

KantoFourIsland_Mart_Text_Obj1:
	.string "En esta tienda se vende de todo para la\n"
	.string "CUEVA GLACIADA.\p"
	.string "¡No te olvides del ANTIHIELO!$"

KantoFourIsland_Mart_Text_Obj2:
	.string "En realidad, ARCHI7 está en una zona\n"
	.string "cálida.\p"
	.string "Pero hay una excepción de la que quiero\n"
	.string "hablarte.\p"
	.string "La CUEVA GLACIADA es un lugar frío por\n"
	.string "el POKéMON que la habita.$"

