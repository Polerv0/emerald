@ KantoRoute25_SeaCottage: generado por tools/kanto/convert.py a partir de Route25_SeaCottage_Frlg. No editar a mano.
KantoRoute25_SeaCottage_MapScripts::
	.byte 0

KantoRoute25_SeaCottage_EventScript_Sign0::
	msgbox KantoRoute25_SeaCottage_Text_Sign0, MSGBOX_SIGN
	end

KantoRoute25_SeaCottage_EventScript_Bill::
	lock
	faceplayer
	goto_if_set FLAG_KANTO_RECEIVED_EEVEE, KantoRoute25_SeaCottage_EventScript_BillAfter
	msgbox KantoRoute25_SeaCottage_Text_BillHello, MSGBOX_DEFAULT
	givemon SPECIES_EEVEE, 50
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, KantoRoute25_SeaCottage_EventScript_BillNoRoom
	playfanfare MUS_OBTAIN_ITEM
	message KantoRoute25_SeaCottage_Text_ReceivedEevee
	waitmessage
	waitfanfare
	setflag FLAG_KANTO_RECEIVED_EEVEE
	msgbox KantoRoute25_SeaCottage_Text_BillEevee, MSGBOX_DEFAULT
	release
	end

KantoRoute25_SeaCottage_EventScript_BillNoRoom::
	msgbox KantoRoute25_SeaCottage_Text_BillNoRoom, MSGBOX_DEFAULT
	release
	end

KantoRoute25_SeaCottage_EventScript_BillAfter::
	msgbox KantoRoute25_SeaCottage_Text_BillAfter, MSGBOX_DEFAULT
	release
	end


KantoRoute25_SeaCottage_Text_Sign0:
	.string "¡En el monitor del PC aparece el\n"
	.string "TELETRANSPORTE!$"

KantoRoute25_SeaCottage_Text_BillHello:
	.string "¡Hola! Soy BILL, el que inventó el\n"
	.string "sistema de almacenamiento de POKéMON.\p"
	.string "Así que tú eres el CAMPEÓN de HOENN…\p"
	.string "¡Uso tu caja del PC todos los días sin\n"
	.string "saber de quién era!\p"
	.string "Toma, uno de mis EEVEE. Seguro que\n"
	.string "contigo será muy feliz.$"

KantoRoute25_SeaCottage_Text_ReceivedEevee:
	.string "¡{PLAYER} ha recibido un EEVEE!$"

KantoRoute25_SeaCottage_Text_BillEevee:
	.string "EEVEE puede evolucionar de muchas\n"
	.string "formas distintas.\p"
	.string "¡Ve probando piedras y amistad, a ver\n"
	.string "qué sale!$"

KantoRoute25_SeaCottage_Text_BillNoRoom:
	.string "Vaya, no te cabe ni un POKéMON más. Deja\n"
	.string "alguno en el PC y vuelve.$"

KantoRoute25_SeaCottage_Text_BillAfter:
	.string "BILL: Si se te llena el equipo, ¡ya sabes\n"
	.string "dónde está el PC!$"

