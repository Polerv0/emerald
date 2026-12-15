@ KantoPokemonTower_3F: generado por tools/kanto/convert.py a partir de PokemonTower_3F_Frlg. No editar a mano.
KantoPokemonTower_3F_MapScripts::
	.byte 0

KantoPokemonTower_3F_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_PATRICIA, KantoPokemonTower_3F_Text_Obj0_Intro, KantoPokemonTower_3F_Text_Obj0_Defeat
	msgbox KantoPokemonTower_3F_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoPokemonTower_3F_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_CARLY, KantoPokemonTower_3F_Text_Obj1_Intro, KantoPokemonTower_3F_Text_Obj1_Defeat
	msgbox KantoPokemonTower_3F_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoPokemonTower_3F_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_HOPE, KantoPokemonTower_3F_Text_Obj2_Intro, KantoPokemonTower_3F_Text_Obj2_Defeat
	msgbox KantoPokemonTower_3F_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoPokemonTower_3F_EventScript_Obj3::
	finditem ITEM_SPELL_TAG
	end



KantoPokemonTower_3F_Text_Obj0_Intro:
	.string "¡Fuera, espíritu malvado!$"

KantoPokemonTower_3F_Text_Obj0_Defeat:
	.string "¡El espíritu se fue!$"

KantoPokemonTower_3F_Text_Obj0_After:
	.string "¡Mis amigos también estaban fuera de\n"
	.string "sí!$"

KantoPokemonTower_3F_Text_Obj1_Intro:
	.string "Gaaaa… ¡Gaaah!$"

KantoPokemonTower_3F_Text_Obj1_Defeat:
	.string "¿Mmm? ¿Pero qué hago?$"

KantoPokemonTower_3F_Text_Obj1_After:
	.string "¡Perdona! ¡Estaba fuera de mí!$"

KantoPokemonTower_3F_Text_Obj2_Intro:
	.string "Urrg… aaa… Uuuu… graa…$"

KantoPokemonTower_3F_Text_Obj2_Defeat:
	.string "¡Uauu! ¡Estoy salvada!$"

KantoPokemonTower_3F_Text_Obj2_After:
	.string "Hay un espíritu en el sexto piso que no\n"
	.string "descansa en paz.$"

