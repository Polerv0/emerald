@ KantoRoute2: generado por tools/kanto/convert.py a partir de Route2_Frlg. No editar a mano.
KantoRoute2_MapScripts::
	.byte 0

KantoRoute2_EventScript_Obj4::
	finditem ITEM_PP_UP
	end

KantoRoute2_EventScript_Obj5::
	finditem ITEM_MAX_REVIVE
	end

KantoRoute2_EventScript_Sign0::
	msgbox KantoRoute2_Text_Sign0, MSGBOX_SIGN
	end

KantoRoute2_EventScript_Sign1::
	msgbox KantoRoute2_Text_Sign1, MSGBOX_SIGN
	end



KantoRoute2_Text_Sign0:
	.string "CUEVA DIGLETT\p"
	.string "La entrada está bloqueada por un\n"
	.string "derrumbe.$"

KantoRoute2_Text_Sign1:
	.string "RUTA 2\p"
	.string "CIUDAD VERDE - CIUDAD PLATEADA$"

