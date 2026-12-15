@ KantoFiveIsland_LostCave_Room4: generado por tools/kanto/convert.py a partir de FiveIsland_LostCave_Room4_Frlg. No editar a mano.
KantoFiveIsland_LostCave_Room4_MapScripts::
	.byte 0

KantoFiveIsland_LostCave_Room4_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_LAURA, KantoFiveIsland_LostCave_Room4_Text_Obj0_Intro, KantoFiveIsland_LostCave_Room4_Text_Obj0_Defeat
	msgbox KantoFiveIsland_LostCave_Room4_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end



KantoFiveIsland_LostCave_Room4_Text_Obj0_Intro:
	.string "A mí me parece que en esta cueva se\n"
	.string "está cociendo algo.$"

KantoFiveIsland_LostCave_Room4_Text_Obj0_Defeat:
	.string "Como no tomes el túnel adecuado, no\n"
	.string "conseguirás avanzar.$"

KantoFiveIsland_LostCave_Room4_Text_Obj0_After:
	.string "Dicen que en lo más profundo hay\n"
	.string "objetos que nadie ha recogido nunca.$"

