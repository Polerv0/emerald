@ KantoFourIsland: generado por tools/kanto/convert.py a partir de FourIsland_Frlg. No editar a mano.
KantoFourIsland_MapScripts::
	.byte 0

KantoFourIsland_EventScript_Obj5::
	msgbox KantoFourIsland_Text_Obj5, MSGBOX_NPC
	end

KantoFourIsland_EventScript_Obj7::
	finditem ITEM_STAR_PIECE
	end

KantoFourIsland_EventScript_Obj8::
	finditem ITEM_STARDUST
	end

KantoFourIsland_EventScript_Obj10::
	msgbox KantoFourIsland_Text_Obj10, MSGBOX_NPC
	end

KantoFourIsland_EventScript_Obj11::
	msgbox KantoFourIsland_Text_Obj11, MSGBOX_NPC
	end

KantoFourIsland_EventScript_Sign0::
	msgbox KantoFourIsland_Text_Sign0, MSGBOX_SIGN
	end

KantoFourIsland_EventScript_Sign3::
	msgbox KantoFourIsland_Text_Sign3, MSGBOX_SIGN
	end



KantoFourIsland_Text_Obj5:
	.string "LORELEI ha vuelto.\p"
	.string "Creo que la vida de la ciudad le\n"
	.string "resultaba demasiado estresante...$"

KantoFourIsland_Text_Obj10:
	.string "¡Uyyy, qué fresquito!\p"
	.string "Me he hecho un granizado con hielo de la\n"
	.string "CUEVA GLACIADA.\p"
	.string "¡Está fresquito y riquísimo!$"

KantoFourIsland_Text_Obj11:
	.string "¡Me has encontrado! ¡No se lo digas a\n"
	.string "LORELEI!\p"
	.string "¿Sabías que LORELEI tiene un montón de\n"
	.string "muñecos de peluche?\p"
	.string "¡Cada vez que vuelve a ISLA QUARTA,\n"
	.string "aumenta la colección!$"

KantoFourIsland_Text_Sign0:
	.string "ISLA QUARTA\p"
	.string "La isla cálida, azul y rara.$"

KantoFourIsland_Text_Sign3:
	.string "CASA DE LORELEI$"

