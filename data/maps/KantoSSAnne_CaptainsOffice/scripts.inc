@ KantoSSAnne_CaptainsOffice: generado por tools/kanto/convert.py a partir de SSAnne_CaptainsOffice_Frlg. No editar a mano.
KantoSSAnne_CaptainsOffice_MapScripts::
	.byte 0

KantoSSAnne_CaptainsOffice_EventScript_Sign0::
	msgbox KantoSSAnne_CaptainsOffice_Text_Sign0, MSGBOX_SIGN
	end

KantoSSAnne_CaptainsOffice_EventScript_Sign1::
	msgbox KantoSSAnne_CaptainsOffice_Text_Sign1, MSGBOX_SIGN
	end

KantoSSAnne_CaptainsOffice_EventScript_Sign2::
	msgbox KantoSSAnne_CaptainsOffice_Text_Sign2, MSGBOX_SIGN
	end

KantoSSAnne_CaptainsOffice_EventScript_Captain::
	lock
	faceplayer
	goto_if_set FLAG_KANTO_RECEIVED_LUCKY_EGG, KantoSSAnne_CaptainsOffice_EventScript_CaptainAfter
	msgbox KantoSSAnne_CaptainsOffice_Text_Seasick, MSGBOX_DEFAULT
	closemessage
	delay 30
	msgbox KantoSSAnne_CaptainsOffice_Text_Better, MSGBOX_DEFAULT
	giveitem ITEM_LUCKY_EGG
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_KANTO_RECEIVED_LUCKY_EGG
	msgbox KantoSSAnne_CaptainsOffice_Text_After, MSGBOX_DEFAULT
	release
	end

KantoSSAnne_CaptainsOffice_EventScript_CaptainAfter::
	msgbox KantoSSAnne_CaptainsOffice_Text_After, MSGBOX_DEFAULT
	release
	end


KantoSSAnne_CaptainsOffice_Text_Sign0:
	.string "Cómo combatir el mareo… ¡El CAPITÁN\n"
	.string "está leyendo esto!$"

KantoSSAnne_CaptainsOffice_Text_Sign1:
	.string "¡Puaj! ¡No debería haber mirado!$"

KantoSSAnne_CaptainsOffice_Text_Sign2:
	.string "Cómo combatir el mareo… ¡El CAPITÁN\n"
	.string "está leyendo esto!$"

KantoSSAnne_CaptainsOffice_Text_Seasick:
	.string "CAPITÁN: ¡Puajj! Me siento fatal. Me he\n"
	.string "mareado…\p"
	.string "Un capitán mareado en su propio barco…\n"
	.string "¡Qué vergüenza!\p"
	.string "{PLAYER} le frota la espalda al CAPITÁN…$"

KantoSSAnne_CaptainsOffice_Text_Better:
	.string "CAPITÁN: ¡Uff! ¡Gracias! Ya me siento\n"
	.string "mucho mejor…\p"
	.string "Te mostraría mi técnica de CORTE, pero\n"
	.string "seguro que ya la conoces.\p"
	.string "Toma, mejor quédate con esto. Me lo\n"
	.string "regaló un pasajero de otra región.$"

KantoSSAnne_CaptainsOffice_Text_After:
	.string "CAPITÁN: El HUEVO SUERTE hace que el\n"
	.string "POKéMON que lo lleva gane más\l"
	.string "experiencia.\p"
	.string "¡Que tengas buen viaje, CAMPEÓN!$"

