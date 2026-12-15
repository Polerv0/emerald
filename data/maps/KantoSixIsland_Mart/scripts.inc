@ KantoSixIsland_Mart: generado por tools/kanto/convert.py a partir de SixIsland_Mart_Frlg. No editar a mano.
KantoSixIsland_Mart_MapScripts::
	.byte 0

KantoSixIsland_Mart_EventScript_Obj0::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart KantoSixIsland_Mart_Pokemart0
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

KantoSixIsland_Mart_EventScript_Obj1::
	msgbox KantoSixIsland_Mart_Text_Obj1, MSGBOX_NPC
	end

KantoSixIsland_Mart_EventScript_Obj2::
	msgbox KantoSixIsland_Mart_Text_Obj2, MSGBOX_NPC
	end


	.align 2
KantoSixIsland_Mart_Pokemart0:
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_TIMER_BALL
	.2byte ITEM_NET_BALL
	.2byte ITEM_MAX_POTION
	.2byte ITEM_FULL_RESTORE
	.2byte ITEM_REVIVE
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_MAX_REPEL
	.2byte ITEM_ESCAPE_ROPE
	.2byte ITEM_DREAM_MAIL
	pokemartlistend

KantoSixIsland_Mart_Text_Obj1:
	.string "¡Juega con los POKéMON y vivirás mucho\n"
	.string "tiempo!\p"
	.string "Mira a AGATHA, por ejemplo.\p"
	.string "Es el miembro de más edad del ALTO\n"
	.string "MANDO.\p"
	.string "¡A mí me anima a superarme día a día!$"

KantoSixIsland_Mart_Text_Obj2:
	.string "Debería escribir alguna CARTA...$"

