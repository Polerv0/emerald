@ KantoFuchsiaCity_Mart: generado por tools/kanto/convert.py a partir de FuchsiaCity_Mart_Frlg. No editar a mano.
KantoFuchsiaCity_Mart_MapScripts::
	.byte 0

KantoFuchsiaCity_Mart_EventScript_Obj0::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart KantoFuchsiaCity_Mart_Pokemart0
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

KantoFuchsiaCity_Mart_EventScript_Obj1::
	msgbox KantoFuchsiaCity_Mart_Text_Obj1, MSGBOX_NPC
	end

KantoFuchsiaCity_Mart_EventScript_Obj2::
	msgbox KantoFuchsiaCity_Mart_Text_Obj2, MSGBOX_NPC
	end


	.align 2
KantoFuchsiaCity_Mart_Pokemart0:
	.2byte ITEM_GREAT_BALL
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_SAFARI_BALL
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_MAX_POTION
	.2byte ITEM_FULL_RESTORE
	.2byte ITEM_REVIVE
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_ANTIDOTE
	.2byte ITEM_MAX_REPEL
	pokemartlistend

KantoFuchsiaCity_Mart_Text_Obj1:
	.string "Contra KOGA, lleva muchos ANTÍDOTOS.\n"
	.string "¡Créeme!$"

KantoFuchsiaCity_Mart_Text_Obj2:
	.string "Las SAFARI BALL ya no sirven para\n"
	.string "nada… pero son muy bonitas.$"

