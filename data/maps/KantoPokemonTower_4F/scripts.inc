@ KantoPokemonTower_4F: generado por tools/kanto/convert.py a partir de PokemonTower_4F_Frlg. No editar a mano.
KantoPokemonTower_4F_MapScripts::
	.byte 0

KantoPokemonTower_4F_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_LAUREL, KantoPokemonTower_4F_Text_Obj0_Intro, KantoPokemonTower_4F_Text_Obj0_Defeat
	msgbox KantoPokemonTower_4F_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoPokemonTower_4F_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_JODY, KantoPokemonTower_4F_Text_Obj1_Intro, KantoPokemonTower_4F_Text_Obj1_Defeat
	msgbox KantoPokemonTower_4F_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoPokemonTower_4F_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_PAULA, KantoPokemonTower_4F_Text_Obj2_Intro, KantoPokemonTower_4F_Text_Obj2_Defeat
	msgbox KantoPokemonTower_4F_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoPokemonTower_4F_EventScript_Obj3::
	finditem ITEM_MAX_ELIXIR
	end

KantoPokemonTower_4F_EventScript_Obj4::
	finditem ITEM_REAPER_CLOTH
	end

KantoPokemonTower_4F_EventScript_Obj5::
	finditem ITEM_DUSK_BALL
	end



KantoPokemonTower_4F_Text_Obj0_Intro:
	.string "¡Te vas a enterar! ¡Guaaah!$"

KantoPokemonTower_4F_Text_Obj0_Defeat:
	.string "¿Qué?$"

KantoPokemonTower_4F_Text_Obj0_After:
	.string "¡Los espíritus están muy alterados!$"

KantoPokemonTower_4F_Text_Obj1_Intro:
	.string "Uuuuuu… ¡Vencerme no, tú a mí!$"

KantoPokemonTower_4F_Text_Obj1_Defeat:
	.string "¿Eh? ¿Quién? ¿Qué?$"

KantoPokemonTower_4F_Text_Obj1_After:
	.string "¡Que descansen los POKéMON\n"
	.string "debilitados!$"

KantoPokemonTower_4F_Text_Obj2_Intro:
	.string "¡Un GHOST! ¡No! ¡Guaaah!$"

KantoPokemonTower_4F_Text_Obj2_Defeat:
	.string "¿Dónde está GHOST?$"

KantoPokemonTower_4F_Text_Obj2_After:
	.string "Debo de haberlo soñado…$"

