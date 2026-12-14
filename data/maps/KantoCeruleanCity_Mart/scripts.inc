@ KantoCeruleanCity_Mart: generado por tools/kanto/convert.py a partir de CeruleanCity_Mart_Frlg. No editar a mano.
KantoCeruleanCity_Mart_MapScripts::
	.byte 0

KantoCeruleanCity_Mart_EventScript_Obj0::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart KantoCeruleanCity_Mart_Pokemart0
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

KantoCeruleanCity_Mart_EventScript_Obj1::
	msgbox KantoCeruleanCity_Mart_Text_Obj1, MSGBOX_NPC
	end

KantoCeruleanCity_Mart_EventScript_Obj2::
	msgbox KantoCeruleanCity_Mart_Text_Obj2, MSGBOX_NPC
	end


	.align 2
KantoCeruleanCity_Mart_Pokemart0:
	.2byte ITEM_POKE_BALL
	.2byte ITEM_GREAT_BALL
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_DIVE_BALL
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_MAX_POTION
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_REVIVE
	.2byte ITEM_MAX_REPEL
	.2byte ITEM_ESCAPE_ROPE
	pokemartlistend

KantoCeruleanCity_Mart_Text_Obj1:
	.string "Las BUCEO BALL son perfectas para\n"
	.string "capturar POKéMON de agua.$"

KantoCeruleanCity_Mart_Text_Obj2:
	.string "¿Vas al GIMNASIO? ¡No olvides las\n"
	.string "REVIVIR!$"

