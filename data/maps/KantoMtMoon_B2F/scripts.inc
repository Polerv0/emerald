@ KantoMtMoon_B2F: generado por tools/kanto/convert.py a partir de MtMoon_B2F_Frlg. No editar a mano.
KantoMtMoon_B2F_MapScripts::
	.byte 0

KantoMtMoon_B2F_EventScript_Obj2::
	msgbox KantoMtMoon_B2F_Text_Obj2, MSGBOX_NPC
	end

KantoMtMoon_B2F_EventScript_Obj4::
	trainerbattle_single TRAINER_KANTO_GORDON, KantoMtMoon_B2F_Text_Obj4_Intro, KantoMtMoon_B2F_Text_Obj4_Defeat
	msgbox KantoMtMoon_B2F_Text_Obj4_After, MSGBOX_AUTOCLOSE
	end

KantoMtMoon_B2F_EventScript_Obj7::
	finditem ITEM_STAR_PIECE
	end

KantoMtMoon_B2F_EventScript_Obj8::
	finditem ITEM_PP_UP
	end

KantoMtMoon_B2F_EventScript_Obj9::
	finditem ITEM_REVIVE
	end



KantoMtMoon_B2F_Text_Obj2:
	.string "¡Los fósiles de este monte se los\n"
	.string "llevaron al MUSEO de PLATEADA!\p"
	.string "Cuando reabra, podrás verlos.$"

KantoMtMoon_B2F_Text_Obj4_Intro:
	.string "¡Llevo tres días excavando! ¡No me\n"
	.string "interrumpas!$"

KantoMtMoon_B2F_Text_Obj4_Defeat:
	.string "¡Has removido toda la tierra!$"

KantoMtMoon_B2F_Text_Obj4_After:
	.string "Seguiré excavando. Seguro que\n"
	.string "encuentro algo.$"

