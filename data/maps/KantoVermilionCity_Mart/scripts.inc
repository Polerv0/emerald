@ KantoVermilionCity_Mart: generado por tools/kanto/convert.py a partir de VermilionCity_Mart_Frlg. No editar a mano.
KantoVermilionCity_Mart_MapScripts::
	.byte 0

KantoVermilionCity_Mart_EventScript_Obj0::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart KantoVermilionCity_Mart_Pokemart0
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

KantoVermilionCity_Mart_EventScript_Obj1::
	msgbox KantoVermilionCity_Mart_Text_Obj1, MSGBOX_NPC
	end

KantoVermilionCity_Mart_EventScript_Obj2::
	msgbox KantoVermilionCity_Mart_Text_Obj2, MSGBOX_NPC
	end


	.align 2
KantoVermilionCity_Mart_Pokemart0:
	.2byte ITEM_POKE_BALL
	.2byte ITEM_GREAT_BALL
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_NET_BALL
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_MAX_POTION
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_PARALYZE_HEAL
	.2byte ITEM_REVIVE
	.2byte ITEM_MAX_REPEL
	pokemartlistend

KantoVermilionCity_Mart_Text_Obj1:
	.string "Contra SURGE, lleva ANTIPARALIZADORES.\n"
	.string "¡Te lo digo por experiencia!$"

KantoVermilionCity_Mart_Text_Obj2:
	.string "Los marineros que llegan al puerto\n"
	.string "compran aquí sus provisiones.$"

