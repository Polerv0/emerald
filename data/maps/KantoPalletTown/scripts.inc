@ PUEBLO PALETA (Kanto, postgame). Se llega en barco desde el puerto de Portual.
KantoPalletTown_MapScripts::
	.byte 0

KantoPalletTown_EventScript_Sailor::
	lock
	faceplayer
	msgbox KantoPalletTown_Text_SailorBackToHoenn, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, KantoPalletTown_EventScript_SailorStay
	msgbox KantoPalletTown_Text_SailorAllAboard, MSGBOX_DEFAULT
	closemessage
	playse SE_SHIP
	fadescreen FADE_TO_BLACK
	warp MAP_LILYCOVE_CITY_HARBOR, 14, 12
	waitstate
	release
	end

KantoPalletTown_EventScript_SailorStay::
	msgbox KantoPalletTown_Text_SailorStay, MSGBOX_DEFAULT
	release
	end

KantoPalletTown_EventScript_Woman::
	msgbox KantoPalletTown_Text_Woman, MSGBOX_NPC
	end

KantoPalletTown_EventScript_FatMan::
	msgbox KantoPalletTown_Text_FatMan, MSGBOX_NPC
	end

KantoPalletTown_EventScript_LabSign::
	msgbox KantoPalletTown_Text_LabSign, MSGBOX_SIGN
	end

KantoPalletTown_EventScript_TownSign::
	msgbox KantoPalletTown_Text_TownSign, MSGBOX_SIGN
	end

KantoPalletTown_EventScript_RedHouseSign::
	msgbox KantoPalletTown_Text_RedHouseSign, MSGBOX_SIGN
	end

KantoPalletTown_EventScript_BlueHouseSign::
	msgbox KantoPalletTown_Text_BlueHouseSign, MSGBOX_SIGN
	end

KantoPalletTown_Text_SailorBackToHoenn:
	.string "MARINERO: ¿Volvemos a HOENN?\n"
	.string "El barco zarpa hacia PORTUAL.$"

KantoPalletTown_Text_SailorAllAboard:
	.string "MARINERO: ¡Todos a bordo!\n"
	.string "¡Rumbo a PORTUAL!$"

KantoPalletTown_Text_SailorStay:
	.string "MARINERO: Tranquilo, aquí te espero.\n"
	.string "Disfruta de KANTO.$"

KantoPalletTown_Text_Woman:
	.string "Aquí empezó su viaje el CAMPEÓN\n"
	.string "más famoso de KANTO.\p"
	.string "Y ahora llega uno de HOENN…\n"
	.string "¡Qué emoción!$"

KantoPalletTown_Text_FatMan:
	.string "El PROF. OAK lleva días hablando\n"
	.string "de un entrenador que viene de HOENN.\p"
	.string "Su laboratorio es el edificio grande\n"
	.string "de abajo.$"

KantoPalletTown_Text_LabSign:
	.string "LABORATORIO POKéMON\n"
	.string "del PROF. OAK$"

KantoPalletTown_Text_TownSign:
	.string "PUEBLO PALETA\n"
	.string "Un pueblo puro y blanco.$"

KantoPalletTown_Text_RedHouseSign:
	.string "Casa de ROJO$"

KantoPalletTown_Text_BlueHouseSign:
	.string "Casa de AZUL$"
