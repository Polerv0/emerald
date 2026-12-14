@ KantoPokemonLeague_ChampionsRoom: generado por tools/kanto/convert.py a partir de PokemonLeague_ChampionsRoom_Frlg. No editar a mano.
KantoPokemonLeague_ChampionsRoom_MapScripts::
	.byte 0


KantoPokemonLeague_ChampionsRoom_EventScript_Adrian::
	lock
	faceplayer
	msgbox KantoPokemonLeague_ChampionsRoom_Text_Intro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_ADRIAN, KantoPokemonLeague_ChampionsRoom_Text_Defeat
	msgbox KantoPokemonLeague_ChampionsRoom_Text_Post, MSGBOX_DEFAULT
	closemessage
	setflag FLAG_KANTO_CHAMPION
	setflag FLAG_KANTO_HOF_PENDING
	clearflag FLAG_KANTO_DEFEATED_LORELEI
	clearflag FLAG_KANTO_DEFEATED_BRUNO
	clearflag FLAG_KANTO_DEFEATED_AGATHA
	clearflag FLAG_KANTO_DEFEATED_LANCE
	warp MAP_KANTO_POKEMON_LEAGUE_HALL_OF_FAME, 5, 9
	waitstate
	release
	end


KantoPokemonLeague_ChampionsRoom_Text_Intro:
	.string "ADRIAN: Así que tú eres el CAMPEÓN de\n"
	.string "HOENN.\p"
	.string "Has vencido a los ocho líderes y al ALTO\n"
	.string "MANDO de KANTO. Impresionante.\p"
	.string "Yo también empecé con un TREECKO,\n"
	.string "¿sabes? Viajé hasta aquí desde HOENN y\l"
	.string "me quedé.\p"
	.string "Ahora soy el CAMPEÓN de KANTO… ¡y no\n"
	.string "pienso cederte el título tan\l"
	.string "fácilmente!$"

KantoPokemonLeague_ChampionsRoom_Text_Defeat:
	.string "Increíble… Eres el entrenador más\n"
	.string "fuerte que he visto.$"

KantoPokemonLeague_ChampionsRoom_Text_Post:
	.string "ADRIAN: Felicidades. Desde hoy eres el\n"
	.string "CAMPEÓN de HOENN y de KANTO.\p"
	.string "Ven conmigo. Tu nombre merece estar en\n"
	.string "el SALÓN DE LA FAMA.$"

