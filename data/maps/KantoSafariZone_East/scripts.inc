@ KantoSafariZone_East: generado por tools/kanto/convert.py a partir de SafariZone_East_Frlg. No editar a mano.
KantoSafariZone_East_MapScripts::
	.byte 0

KantoSafariZone_East_EventScript_Obj0::
	finditem ITEM_MAX_POTION
	end

KantoSafariZone_East_EventScript_Obj1::
	finditem ITEM_FULL_RESTORE
	end

KantoSafariZone_East_EventScript_Obj2::
	finditem ITEM_TM_SUNNY_DAY
	end

KantoSafariZone_East_EventScript_Obj3::
	finditem ITEM_LEAF_STONE
	end

KantoSafariZone_East_EventScript_Sign0::
	msgbox KantoSafariZone_East_Text_Sign0, MSGBOX_SIGN
	end

KantoSafariZone_East_EventScript_Sign1::
	msgbox KantoSafariZone_East_Text_Sign1, MSGBOX_SIGN
	end



KantoSafariZone_East_Text_Sign0:
	.string "ZONA 1 OESTE: ZONA CENTRAL$"

KantoSafariZone_East_Text_Sign1:
	.string "CASA DE REPOSO$"

