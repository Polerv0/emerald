@ KantoCeladonCity_DepartmentStore_2F: generado por tools/kanto/convert.py a partir de CeladonCity_DepartmentStore_2F_Frlg. No editar a mano.
KantoCeladonCity_DepartmentStore_2F_MapScripts::
	.byte 0

KantoCeladonCity_DepartmentStore_2F_EventScript_Obj0::
	msgbox KantoCeladonCity_DepartmentStore_2F_Text_Obj0, MSGBOX_NPC
	end

KantoCeladonCity_DepartmentStore_2F_EventScript_Obj1::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart KantoCeladonCity_DepartmentStore_2F_Pokemart1
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

KantoCeladonCity_DepartmentStore_2F_EventScript_Obj2::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart KantoCeladonCity_DepartmentStore_2F_Pokemart2
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

KantoCeladonCity_DepartmentStore_2F_EventScript_Obj3::
	msgbox KantoCeladonCity_DepartmentStore_2F_Text_Obj3, MSGBOX_NPC
	end


	.align 2
KantoCeladonCity_DepartmentStore_2F_Pokemart1:
	.2byte ITEM_GREAT_BALL
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_MAX_POTION
	.2byte ITEM_FULL_RESTORE
	.2byte ITEM_REVIVE
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_MAX_REPEL
	.2byte ITEM_ESCAPE_ROPE
	pokemartlistend

	.align 2
KantoCeladonCity_DepartmentStore_2F_Pokemart2:
	.2byte ITEM_TM04
	.2byte ITEM_TM08
	.2byte ITEM_TM13
	.2byte ITEM_TM17
	.2byte ITEM_TM24
	.2byte ITEM_TM26
	.2byte ITEM_TM29
	.2byte ITEM_TM30
	.2byte ITEM_TM35
	.2byte ITEM_TM36
	pokemartlistend

KantoCeladonCity_DepartmentStore_2F_Text_Obj0:
	.string "¡Las MT se pueden usar tantas veces\n"
	.string "como quieras!$"

KantoCeladonCity_DepartmentStore_2F_Text_Obj3:
	.string "¡Le voy a enseñar RAYO HIELO a mi\n"
	.string "POKéMON de agua para ganar a ERIKA!$"

