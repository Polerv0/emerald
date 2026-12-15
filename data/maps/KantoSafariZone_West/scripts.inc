@ KantoSafariZone_West: generado por tools/kanto/convert.py a partir de SafariZone_West_Frlg. No editar a mano.
KantoSafariZone_West_MapScripts::
	.byte 0

KantoSafariZone_West_EventScript_Obj0::
	finditem ITEM_RARE_CANDY
	end

KantoSafariZone_West_EventScript_Obj1::
	finditem ITEM_TM_DOUBLE_TEAM
	end

KantoSafariZone_West_EventScript_Obj2::
	finditem ITEM_MAX_POTION
	end

KantoSafariZone_West_EventScript_Obj3::
	finditem ITEM_MAX_REVIVE
	end

KantoSafariZone_West_EventScript_Sign1::
	msgbox KantoSafariZone_West_Text_Sign1, MSGBOX_SIGN
	end

KantoSafariZone_West_EventScript_Sign2::
	msgbox KantoSafariZone_West_Text_Sign2, MSGBOX_SIGN
	end

KantoSafariZone_West_EventScript_Sign3::
	msgbox KantoSafariZone_West_Text_Sign3, MSGBOX_SIGN
	end



KantoSafariZone_West_Text_Sign1:
	.string "PISTAS ENTRENADOR\p"
	.string "¡Operación Exploración de la zona! ¡La\n"
	.string "búsqueda de la CASA SECRETA!$"

KantoSafariZone_West_Text_Sign2:
	.string "ZONA 3 ESTE: ZONA CENTRAL$"

KantoSafariZone_West_Text_Sign3:
	.string "CASA DE REPOSO$"

