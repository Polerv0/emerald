@ Generado por tools/poler/generar_exhibicion.py. No editar a mano.
@ Combate de exhibición POLER contra ADRIAN en Ciudad Algaria (postgame).

@ Llamado desde MossdeepCity_OnTransition
Exhibicion_EventScript_MossdeepCheck::
	setflag FLAG_HIDE_EXHIB_POLER
	setflag FLAG_HIDE_EXHIB_ADRIAN
	goto_if_set FLAG_EXHIBICION_HECHA, Exhibicion_EventScript_Return
	goto_if_unset FLAG_KANTO_CHAMPION, Exhibicion_EventScript_Return
	goto_if_lt VAR_POLER_STATE, 20, Exhibicion_EventScript_Return
	clearflag FLAG_HIDE_EXHIB_POLER
	clearflag FLAG_HIDE_EXHIB_ADRIAN
Exhibicion_EventScript_Return:
	return

Exhibicion_EventScript_Talk::
	lock
	faceplayer
	playbgm MUS_ENCOUNTER_ADRIAN, TRUE
	goto_if_set FLAG_TEMP_1, Exhibicion_EventScript_Choose
	msgbox Exhibicion_Text_Intro, MSGBOX_DEFAULT
	setflag FLAG_TEMP_1
Exhibicion_EventScript_Choose:
	message Exhibicion_Text_Ask
	waitmessage
	dynmultichoice 21, 6, TRUE, 2, 0, DYN_MULTICHOICE_CB_NONE, Exhibicion_Text_OptPoler, Exhibicion_Text_OptAdrian
	copyvar VAR_0x8004, VAR_RESULT
	call_if_eq VAR_0x8004, 0, Exhibicion_EventScript_ChosePoler
	call_if_eq VAR_0x8004, 1, Exhibicion_EventScript_ChoseAdrian
	msgbox Exhibicion_Text_Confirm, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Exhibicion_EventScript_Later
	closemessage
	special Exhibicion_Preparar
	goto_if_eq VAR_0x8004, 1, Exhibicion_EventScript_BattleAsAdrian
	trainerbattle_earlyrival TRAINER_ADRIAN_EXHIBICION, RIVAL_BATTLE_HEAL_AFTER, Exhibicion_Text_AdrianDefeat, Exhibicion_Text_AdrianWin
	special Exhibicion_Restaurar
	@ Llevabas a POLER: si has ganado tú, ha ganado POLER
	goto_if_eq VAR_RESULT, TRUE, Exhibicion_EventScript_WinnerAdrian
	goto Exhibicion_EventScript_WinnerPoler

Exhibicion_EventScript_BattleAsAdrian:
	trainerbattle_earlyrival TRAINER_POLER_EXHIBICION, RIVAL_BATTLE_HEAL_AFTER, Exhibicion_Text_PolerDefeat, Exhibicion_Text_PolerWin
	special Exhibicion_Restaurar
	@ Llevabas a ADRIAN: si has ganado tú, ha ganado ADRIAN
	goto_if_eq VAR_RESULT, TRUE, Exhibicion_EventScript_WinnerPoler
	goto Exhibicion_EventScript_WinnerAdrian

Exhibicion_EventScript_WinnerPoler:
	msgbox Exhibicion_Text_WinnerPoler, MSGBOX_DEFAULT
	goto Exhibicion_EventScript_End

Exhibicion_EventScript_WinnerAdrian:
	msgbox Exhibicion_Text_WinnerAdrian, MSGBOX_DEFAULT
Exhibicion_EventScript_End:
	msgbox Exhibicion_Text_Goodbye, MSGBOX_DEFAULT
	closemessage
	fadedefaultbgm
	setflag FLAG_EXHIBICION_HECHA
	removeobject LOCALID_EXHIB_POLER
	removeobject LOCALID_EXHIB_ADRIAN
	release
	end

Exhibicion_EventScript_ChosePoler:
	msgbox Exhibicion_Text_ChosePoler, MSGBOX_DEFAULT
	return

Exhibicion_EventScript_ChoseAdrian:
	msgbox Exhibicion_Text_ChoseAdrian, MSGBOX_DEFAULT
	return

Exhibicion_EventScript_Later:
	msgbox Exhibicion_Text_Later, MSGBOX_DEFAULT
	fadedefaultbgm
	release
	end

Exhibicion_Text_Intro:
	.string "POLER: ¡{PLAYER}! ¡Mira quién ha vuelto a\n"
	.string "ALGARIA!\p"
	.string "ADRIAN: Hola otra vez, {PLAYER}. Te dije que nos\n"
	.string "buscaras aquí.\p"
	.string "POLER: ADRIAN es mi mejor amigo. Él me\n"
	.string "animó a hacerme entrenador...\p"
	.string "...y me regaló a BELDUM el día que\n"
	.string "empecé.\p"
	.string "ADRIAN: Y mírale ahora: un METAGROSS\n"
	.string "variocolor y un rival que es CAMPEÓN.\p"
	.string "POLER: ¡Hoy por fin vamos a combatir él\n"
	.string "y yo en serio!\p"
	.string "ADRIAN: Pero queremos pedirte algo, {PLAYER}.\p"
	.string "POLER: ¡Que lleves tú a uno de los dos!\n"
	.string "Con su equipo, todos a nivel 85.\p"
	.string "ADRIAN: Solo vale la megaevolución:\n"
	.string "nada de TERA ni DINAMAX. Y sin usar la\l"
	.string "MOCHILA.$"

Exhibicion_Text_Ask:
	.string "¿A quién vas a llevar?$"

Exhibicion_Text_ChosePoler:
	.string "POLER: ¡Sí! ¡Tú y mi METAGROSS juntos!\n"
	.string "¡Vamos a por él!\p"
	.string "ADRIAN: Dos contra uno, ¿eh? Me parece\n"
	.string "justo.$"

Exhibicion_Text_ChoseAdrian:
	.string "ADRIAN: Buena elección. Cuida bien de mi\n"
	.string "SCEPTILE.\p"
	.string "POLER: ¡¿Contra mí?! ¡Ni con ADRIAN a tu\n"
	.string "lado me vas a ganar!$"

Exhibicion_Text_Confirm:
	.string "¿Empezamos el combate?$"

Exhibicion_Text_Later:
	.string "POLER: ¡Avísanos cuando estés listo!$"

Exhibicion_Text_AdrianDefeat:
	.string "ADRIAN: ¡Increíble! POLER... has crecido\n"
	.string "muchísimo.$"

Exhibicion_Text_AdrianWin:
	.string "ADRIAN: Aún no, POLER. Pero cada vez\n"
	.string "estás más cerca.$"

Exhibicion_Text_PolerDefeat:
	.string "POLER: ¡Argh! ADRIAN sigue estando muy\n"
	.string "arriba...$"

Exhibicion_Text_PolerWin:
	.string "POLER: ¡LO HE HECHO! ¡He ganado a\n"
	.string "ADRIAN!$"

Exhibicion_Text_WinnerPoler:
	.string "POLER: ¡He ganado a ADRIAN! ¡Al que me\n"
	.string "lo enseñó todo!\p"
	.string "ADRIAN: El alumno ha superado al\n"
	.string "maestro. Estoy orgulloso de ti, POLER.$"

Exhibicion_Text_WinnerAdrian:
	.string "ADRIAN: Buen combate. Pero aún te\n"
	.string "queda camino, POLER.\p"
	.string "POLER: ¡La próxima vez será la mía! Como\n"
	.string "siempre.$"

Exhibicion_Text_Goodbye:
	.string "ADRIAN: Gracias, {PLAYER}. Ha sido un combate\n"
	.string "que no olvidaremos.\p"
	.string "POLER: ¡Nos vamos a entrenar juntos!\n"
	.string "¡Hasta pronto, {PLAYER}!$"

Exhibicion_Text_OptPoler:
	.string "POLER$"

Exhibicion_Text_OptAdrian:
	.string "ADRIAN$"
