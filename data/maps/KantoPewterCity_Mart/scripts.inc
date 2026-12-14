@ KantoPewterCity_Mart: generado por tools/kanto/convert.py a partir de PewterCity_Mart_Frlg. No editar a mano.
KantoPewterCity_Mart_MapScripts::
	.byte 0

KantoPewterCity_Mart_EventScript_Obj0::
	msgbox KantoPewterCity_Mart_Text_Obj0, MSGBOX_NPC
	end

KantoPewterCity_Mart_EventScript_Obj1::
	msgbox KantoPewterCity_Mart_Text_Obj1, MSGBOX_NPC
	end

KantoPewterCity_Mart_EventScript_Obj2::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart KantoPewterCity_Mart_Pokemart2
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end


	.align 2
KantoPewterCity_Mart_Pokemart2:
	.2byte ITEM_POKE_BALL
	.2byte ITEM_GREAT_BALL
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_MAX_POTION
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_REVIVE
	.2byte ITEM_MAX_REPEL
	.2byte ITEM_ESCAPE_ROPE
	pokemartlistend

KantoPewterCity_Mart_Text_Obj0:
	.string "Con POKéMON de tipo roca, el ataque\n"
	.string "ROCA AFILADA es buenísimo.\p"
	.string "Pero no lo venden aquí…$"

KantoPewterCity_Mart_Text_Obj1:
	.string "¿Vas al GIMNASIO? ¡Lleva muchas\n"
	.string "HIPERPOCIONES!$"

