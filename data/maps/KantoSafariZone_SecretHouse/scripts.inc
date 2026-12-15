@ KantoSafariZone_SecretHouse: generado por tools/kanto/convert.py a partir de SafariZone_SecretHouse_Frlg. No editar a mano.
KantoSafariZone_SecretHouse_MapScripts::
	.byte 0


KantoSafariZone_SecretHouse_EventScript_Attendant::
	lock
	faceplayer
	goto_if_set FLAG_KANTO_RECEIVED_LOPUNNITE, KantoSafariZone_SecretHouse_EventScript_AttendantAfter
	msgbox KantoSafariZone_SecretHouse_Text_Congrats, MSGBOX_DEFAULT
	giveitem ITEM_LOPUNNITE
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_KANTO_RECEIVED_LOPUNNITE
	msgbox KantoSafariZone_SecretHouse_Text_After, MSGBOX_DEFAULT
	release
	end

KantoSafariZone_SecretHouse_EventScript_AttendantAfter::
	msgbox KantoSafariZone_SecretHouse_Text_After, MSGBOX_DEFAULT
	release
	end


KantoSafariZone_SecretHouse_Text_Congrats:
	.string "¡Ah! ¡Por fin!\p"
	.string "¡Eres la primera persona que llega a la\n"
	.string "CASA SECRETA desde que reabrimos!\p"
	.string "¡Enhorabuena! ¡Has ganado!$"

KantoSafariZone_SecretHouse_Text_After:
	.string "Es una LOPUNNITA. Con ella, LOPUNNY\n"
	.string "puede megaevolucionar.\p"
	.string "Los BUNEARY viven en la ZONA SAFARI.\n"
	.string "¡Captura uno y críalo bien!$"

