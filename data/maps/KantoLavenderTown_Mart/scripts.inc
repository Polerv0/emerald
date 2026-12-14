@ KantoLavenderTown_Mart: generado por tools/kanto/convert.py a partir de LavenderTown_Mart_Frlg. No editar a mano.
KantoLavenderTown_Mart_MapScripts::
	.byte 0

KantoLavenderTown_Mart_EventScript_Obj0::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart KantoLavenderTown_Mart_Pokemart0
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

KantoLavenderTown_Mart_EventScript_Obj1::
	msgbox KantoLavenderTown_Mart_Text_Obj1, MSGBOX_NPC
	end

KantoLavenderTown_Mart_EventScript_Obj2::
	msgbox KantoLavenderTown_Mart_Text_Obj2, MSGBOX_NPC
	end

KantoLavenderTown_Mart_EventScript_Obj3::
	msgbox KantoLavenderTown_Mart_Text_Obj3, MSGBOX_NPC
	end


	.align 2
KantoLavenderTown_Mart_Pokemart0:
	.2byte ITEM_GREAT_BALL
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_DUSK_BALL
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_MAX_POTION
	.2byte ITEM_REVIVE
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_MAX_REPEL
	.2byte ITEM_ESCAPE_ROPE
	pokemartlistend

KantoLavenderTown_Mart_Text_Obj1:
	.string "Las DUSK BALL van genial en cuevas y de\n"
	.string "noche.$"

KantoLavenderTown_Mart_Text_Obj2:
	.string "¡Me he comprado una CUERDA HUIDA por si\n"
	.string "me pierdo en el TÚNEL ROCA!$"

KantoLavenderTown_Mart_Text_Obj3:
	.string "Dicen que el SEÑOR FUJI sabe mucho\n"
	.string "sobre un POKéMON muy especial…$"

