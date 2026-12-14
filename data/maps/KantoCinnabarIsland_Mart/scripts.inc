@ KantoCinnabarIsland_Mart: generado por tools/kanto/convert.py a partir de CinnabarIsland_Mart_Frlg. No editar a mano.
KantoCinnabarIsland_Mart_MapScripts::
	.byte 0

KantoCinnabarIsland_Mart_EventScript_Obj0::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart KantoCinnabarIsland_Mart_Pokemart0
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

KantoCinnabarIsland_Mart_EventScript_Obj1::
	msgbox KantoCinnabarIsland_Mart_Text_Obj1, MSGBOX_NPC
	end

KantoCinnabarIsland_Mart_EventScript_Obj2::
	msgbox KantoCinnabarIsland_Mart_Text_Obj2, MSGBOX_NPC
	end


	.align 2
KantoCinnabarIsland_Mart_Pokemart0:
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_DIVE_BALL
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_MAX_POTION
	.2byte ITEM_FULL_RESTORE
	.2byte ITEM_REVIVE
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_BURN_HEAL
	.2byte ITEM_MAX_REPEL
	pokemartlistend

KantoCinnabarIsland_Mart_Text_Obj1:
	.string "Contra BLAINE, compra ANTIQUEMAR.\n"
	.string "¡Muchos!$"

KantoCinnabarIsland_Mart_Text_Obj2:
	.string "Las DIVE BALL funcionan de maravilla\n"
	.string "con los POKéMON del mar.$"

