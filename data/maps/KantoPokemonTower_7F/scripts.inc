@ KantoPokemonTower_7F: generado por tools/kanto/convert.py a partir de PokemonTower_7F_Frlg. No editar a mano.
KantoPokemonTower_7F_MapScripts::
	.byte 0

KantoPokemonTower_7F_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_TOWER_GRUNT_1, KantoPokemonTower_7F_Text_Obj1_Intro, KantoPokemonTower_7F_Text_Obj1_Defeat
	msgbox KantoPokemonTower_7F_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoPokemonTower_7F_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_TOWER_GRUNT_2, KantoPokemonTower_7F_Text_Obj2_Intro, KantoPokemonTower_7F_Text_Obj2_Defeat
	msgbox KantoPokemonTower_7F_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoPokemonTower_7F_EventScript_Obj3::
	trainerbattle_single TRAINER_KANTO_TOWER_GRUNT_3, KantoPokemonTower_7F_Text_Obj3_Intro, KantoPokemonTower_7F_Text_Obj3_Defeat
	msgbox KantoPokemonTower_7F_Text_Obj3_After, MSGBOX_AUTOCLOSE
	end

KantoPokemonTower_7F_EventScript_MrFuji::
	lock
	faceplayer
	goto_if_set FLAG_KANTO_RECEIVED_AUDINITE, KantoPokemonTower_7F_EventScript_MrFujiDone
	goto_if_not_defeated TRAINER_KANTO_TOWER_GRUNT_1, KantoPokemonTower_7F_EventScript_MrFujiRockets
	goto_if_not_defeated TRAINER_KANTO_TOWER_GRUNT_2, KantoPokemonTower_7F_EventScript_MrFujiRockets
	goto_if_not_defeated TRAINER_KANTO_TOWER_GRUNT_3, KantoPokemonTower_7F_EventScript_MrFujiRockets
	msgbox KantoPokemonTower_7F_Text_FujiThanks, MSGBOX_DEFAULT
	giveitem ITEM_AUDINITE
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_KANTO_RECEIVED_AUDINITE
	msgbox KantoPokemonTower_7F_Text_FujiAudinite, MSGBOX_DEFAULT
	release
	end

KantoPokemonTower_7F_EventScript_MrFujiRockets::
	msgbox KantoPokemonTower_7F_Text_FujiRockets, MSGBOX_DEFAULT
	release
	end

KantoPokemonTower_7F_EventScript_MrFujiDone::
	msgbox KantoPokemonTower_7F_Text_FujiDone, MSGBOX_DEFAULT
	release
	end


KantoPokemonTower_7F_Text_Obj1_Intro:
	.string "¿Qué quieres? ¿Qué haces aquí?$"

KantoPokemonTower_7F_Text_Obj1_Defeat:
	.string "¡Me rindo!$"

KantoPokemonTower_7F_Text_Obj1_After:
	.string "¡Voy a olvidar todo esto!$"

KantoPokemonTower_7F_Text_Obj2_Intro:
	.string "El viejo se plantó aquí arriba y empezó\n"
	.string "a decir que estábamos molestando a los\l"
	.string "espíritus.\p"
	.string "¡Nosotros solo buscábamos POKéMON\n"
	.string "fantasma para vender!$"

KantoPokemonTower_7F_Text_Obj2_Defeat:
	.string "¡Por favor! ¡Basta!$"

KantoPokemonTower_7F_Text_Obj2_After:
	.string "¡Los POKéMON sólo sirven para ganar\n"
	.string "dinero!\p"
	.string "¡No te metas en nuestros asuntos!$"

KantoPokemonTower_7F_Text_Obj3_Intro:
	.string "¡No vas a salvar a nadie!$"

KantoPokemonTower_7F_Text_Obj3_Defeat:
	.string "¡No luches contra nosotros, el TEAM\n"
	.string "ROCKET!$"

KantoPokemonTower_7F_Text_Obj3_After:
	.string "ATLAS nos espera en la GUARIDA, bajo el\n"
	.string "CASINO de AZULONA…\p"
	.string "¡Uy! ¡Eso no tenía que decirlo!$"

KantoPokemonTower_7F_Text_FujiRockets:
	.string "SR. FUJI: Esos jóvenes del TEAM ROCKET\n"
	.string "no dejan descansar a los espíritus de\l"
	.string "la TORRE…$"

KantoPokemonTower_7F_Text_FujiThanks:
	.string "SR. FUJI: ¡Gracias! Los espíritus de la\n"
	.string "TORRE por fin podrán descansar.\p"
	.string "Por favor, acepta esto. Me lo regaló una\n"
	.string "entrenadora de KALOS hace muchos años.$"

KantoPokemonTower_7F_Text_FujiAudinite:
	.string "SR. FUJI: Es una AUDINITA. AUDINO\n"
	.string "megaevoluciona y cuida aún mejor de sus\l"
	.string "compañeros.\p"
	.string "Trata bien a tus POKéMON. Ellos te lo\n"
	.string "devolverán siempre.$"

KantoPokemonTower_7F_Text_FujiDone:
	.string "SR. FUJI: Gracias a ti, la TORRE vuelve a\n"
	.string "estar en paz.$"

