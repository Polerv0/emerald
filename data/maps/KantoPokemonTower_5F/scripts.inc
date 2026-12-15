@ KantoPokemonTower_5F: generado por tools/kanto/convert.py a partir de PokemonTower_5F_Frlg. No editar a mano.
KantoPokemonTower_5F_MapScripts::
	.byte 0

KantoPokemonTower_5F_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_RUTH, KantoPokemonTower_5F_Text_Obj0_Intro, KantoPokemonTower_5F_Text_Obj0_Defeat
	msgbox KantoPokemonTower_5F_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoPokemonTower_5F_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_TAMMY, KantoPokemonTower_5F_Text_Obj1_Intro, KantoPokemonTower_5F_Text_Obj1_Defeat
	msgbox KantoPokemonTower_5F_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoPokemonTower_5F_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_KARINA, KantoPokemonTower_5F_Text_Obj2_Intro, KantoPokemonTower_5F_Text_Obj2_Defeat
	msgbox KantoPokemonTower_5F_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoPokemonTower_5F_EventScript_Obj3::
	trainerbattle_single TRAINER_KANTO_JANAE, KantoPokemonTower_5F_Text_Obj3_Intro, KantoPokemonTower_5F_Text_Obj3_Defeat
	msgbox KantoPokemonTower_5F_Text_Obj3_After, MSGBOX_AUTOCLOSE
	end

KantoPokemonTower_5F_EventScript_Obj4::
	msgbox KantoPokemonTower_5F_Text_Obj4, MSGBOX_NPC
	end

KantoPokemonTower_5F_EventScript_Obj5::
	finditem ITEM_NUGGET
	end

KantoPokemonTower_5F_EventScript_Obj6::
	finditem ITEM_CLEANSE_TAG
	end



KantoPokemonTower_5F_Text_Obj0_Intro:
	.string "Ven… con… nosotros…$"

KantoPokemonTower_5F_Text_Obj0_Defeat:
	.string "¡Vaya pesadilla!$"

KantoPokemonTower_5F_Text_Obj0_After:
	.string "¡Estaba fuera de mí!$"

KantoPokemonTower_5F_Text_Obj1_Intro:
	.string "Dame… tu… esencia…$"

KantoPokemonTower_5F_Text_Obj1_Defeat:
	.string "¿Uh?$"

KantoPokemonTower_5F_Text_Obj1_After:
	.string "¡Estaba fuera de mí!$"

KantoPokemonTower_5F_Text_Obj2_Intro:
	.string "¡Zombis!$"

KantoPokemonTower_5F_Text_Obj2_Defeat:
	.string "¿Ja?$"

KantoPokemonTower_5F_Text_Obj2_After:
	.string "¡He recuperado la razón!$"

KantoPokemonTower_5F_Text_Obj3_Intro:
	.string "¡Oooo!… ¡Uuuu!…$"

KantoPokemonTower_5F_Text_Obj3_Defeat:
	.string "¡Uuuu!$"

KantoPokemonTower_5F_Text_Obj3_After:
	.string "¡A pesar de mi entrenamiento me\n"
	.string "atraparon los espíritus!$"

KantoPokemonTower_5F_Text_Obj4:
	.string "¡Ven, ven! ¡Sellé este lugar con magia\n"
	.string "blanca! ¡Aquí puedes descansar!$"

