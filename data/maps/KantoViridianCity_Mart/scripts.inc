@ KantoViridianCity_Mart: generado por tools/kanto/convert.py a partir de ViridianCity_Mart_Frlg. No editar a mano.
KantoViridianCity_Mart_MapScripts::
	.byte 0

KantoViridianCity_Mart_EventScript_Obj0::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart KantoViridianCity_Mart_Pokemart0
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

KantoViridianCity_Mart_EventScript_Obj1::
	msgbox KantoViridianCity_Mart_Text_Obj1, MSGBOX_NPC
	end

KantoViridianCity_Mart_EventScript_Obj2::
	msgbox KantoViridianCity_Mart_Text_Obj2, MSGBOX_NPC
	end


	.align 2
KantoViridianCity_Mart_Pokemart0:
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

KantoViridianCity_Mart_Text_Obj1:
	.string "Aquí venden REPELENTES MÁXIMOS.\p"
	.string "¡Vienen de maravilla para cruzar el\n"
	.string "BOSQUE VERDE sin interrupciones!$"

KantoViridianCity_Mart_Text_Obj2:
	.string "Estoy comprando muchas ULTRA BALLS.\p"
	.string "Dicen que en KANTO hay POKéMON de\n"
	.string "todas las regiones.$"

