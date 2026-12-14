@ KantoSaffronCity_Mart: generado por tools/kanto/convert.py a partir de SaffronCity_Mart_Frlg. No editar a mano.
KantoSaffronCity_Mart_MapScripts::
	.byte 0

KantoSaffronCity_Mart_EventScript_Obj0::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart KantoSaffronCity_Mart_Pokemart0
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

KantoSaffronCity_Mart_EventScript_Obj1::
	msgbox KantoSaffronCity_Mart_Text_Obj1, MSGBOX_NPC
	end

KantoSaffronCity_Mart_EventScript_Obj2::
	msgbox KantoSaffronCity_Mart_Text_Obj2, MSGBOX_NPC
	end


	.align 2
KantoSaffronCity_Mart_Pokemart0:
	.2byte ITEM_GREAT_BALL
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_TIMER_BALL
	.2byte ITEM_QUICK_BALL
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_MAX_POTION
	.2byte ITEM_FULL_RESTORE
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_REVIVE
	.2byte ITEM_MAX_REPEL
	pokemartlistend

KantoSaffronCity_Mart_Text_Obj1:
	.string "Las QUICK BALL funcionan de maravilla\n"
	.string "al principio del combate.$"

KantoSaffronCity_Mart_Text_Obj2:
	.string "Vengo a por RESTAURAR TODO. ¡SABRINA\n"
	.string "no da tregua!$"

