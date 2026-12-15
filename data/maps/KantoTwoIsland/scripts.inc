@ KantoTwoIsland: generado por tools/kanto/convert.py a partir de TwoIsland_Frlg. No editar a mano.
KantoTwoIsland_MapScripts::
	.byte 0

KantoTwoIsland_EventScript_Obj0::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart KantoTwoIsland_Pokemart0
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

KantoTwoIsland_EventScript_Obj1::
	msgbox KantoTwoIsland_Text_Obj1, MSGBOX_NPC
	end

KantoTwoIsland_EventScript_Obj2::
	msgbox KantoTwoIsland_Text_Obj2, MSGBOX_NPC
	end

KantoTwoIsland_EventScript_Obj3::
	msgbox KantoTwoIsland_Text_Obj3, MSGBOX_NPC
	end

KantoTwoIsland_EventScript_Obj4::
	msgbox KantoTwoIsland_Text_Obj4, MSGBOX_NPC
	end

KantoTwoIsland_EventScript_Obj6::
	finditem ITEM_REVIVE
	end

KantoTwoIsland_EventScript_Obj7::
	msgbox KantoTwoIsland_Text_Obj7, MSGBOX_NPC
	end

KantoTwoIsland_EventScript_Obj8::
	msgbox KantoTwoIsland_Text_Obj8, MSGBOX_NPC
	end

KantoTwoIsland_EventScript_Sign0::
	msgbox KantoTwoIsland_Text_Sign0, MSGBOX_SIGN
	end

KantoTwoIsland_EventScript_Sign1::
	msgbox KantoTwoIsland_Text_Sign1, MSGBOX_SIGN
	end

KantoTwoIsland_EventScript_Sign2::
	msgbox KantoTwoIsland_Text_Sign2, MSGBOX_SIGN
	end


	.align 2
KantoTwoIsland_Pokemart0:
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_TIMER_BALL
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_MAX_POTION
	.2byte ITEM_FULL_RESTORE
	.2byte ITEM_REVIVE
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_MAX_REPEL
	.2byte ITEM_RARE_CANDY
	.2byte ITEM_PP_UP
	pokemartlistend

KantoTwoIsland_Text_Obj1:
	.string "El hermano del tendero encontró\n"
	.string "trabajo en los RECREATIVOS.\p"
	.string "Y pretende ahorrar dinero para comprar\n"
	.string "más artículos para la tienda.$"

KantoTwoIsland_Text_Obj2:
	.string "Oye, oye, ¿sabes una cosa?\p"
	.string "Hace poco, vino un ENTRENADOR a la\n"
	.string "ISLA.\p"
	.string "Era uno de los miembros del ALTO MANDO.\n"
	.string "Se llamaba BRUNO.\p"
	.string "Pero se fue decepcionado cuando vio\n"
	.string "que no quedaban bastones de caramelo\l"
	.string "superfuertes.$"

KantoTwoIsland_Text_Obj3:
	.string "Ese tipo de ahí, vino de CIUDAD AZULONA\n"
	.string "para instalarse aquí.\p"
	.string "Montó una tienda con su hermano\n"
	.string "pequeño.\p"
	.string "Ahora vende objetos raros a los\n"
	.string "CAMPEONES como tú.$"

KantoTwoIsland_Text_Obj4:
	.string "¡El experto ENTRENADOR sabe comprar\n"
	.string "objetos raros!$"

KantoTwoIsland_Text_Obj7:
	.string "¡Boing! ¡Boing! ¿Has probado el juego de\n"
	.string "los saltos?\p"
	.string "Los POKéMON que pueden participar...\n"
	.string "¡Boing! ¡Boing!\p"
	.string "¡Algunos dan saltos!\p"
	.string "¡Y otros, dan saaaaaaaaaaaltos!\p"
	.string "¿Lo sabías? ¡Boing! ¡Boing!$"

KantoTwoIsland_Text_Obj8:
	.string "Hay una señora que vive en una casita\n"
	.string "en el cabo.\p"
	.string "Es un poco desconcertante, ¡le tira los\n"
	.string "tejos a los POKéMON!$"

KantoTwoIsland_Text_Sign0:
	.string "ISLA SECUNDA\p"
	.string "Isla ideal para dos.$"

KantoTwoIsland_Text_Sign1:
	.string "RECREATIVOS\p"
	.string "¡Salta y atrapa!$"

KantoTwoIsland_Text_Sign2:
	.string "¡PELIGRO! ¡FUERTES RÁPIDOS!\p"
	.string "Queda terminantemente prohibido\n"
	.string "pescar y bañarse.$"

