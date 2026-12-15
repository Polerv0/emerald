@ ============================================================
@ Rival recurrente POLER  (GENERADO por tools/poler/generar_rival.py)
@ VAR_POLER_STATE: 2k-1 = escena pendiente tras la medalla k, 2k = hecha.
@ 16 -> Calle Victoria pendiente (trigger en CIUDAD COLOSALIA) -> 18
@ 18 + juego terminado -> aparece en CIUDAD ALGARIA -> 20
@ Los combates se pueden perder: el equipo se cura y la historia sigue.
@ Marcador: VAR_POLER_PLAYER_WINS / VAR_POLER_RIVAL_WINS.
@ ============================================================

	.set POLER_RECORD_PLAYER_SWEEP, 0  @ el jugador ha ganado todos
	.set POLER_RECORD_PLAYER_AHEAD, 1  @ el jugador va ganando
	.set POLER_RECORD_TIE,          2
	.set POLER_RECORD_RIVAL_AHEAD,  3  @ POLER va ganando
	.set POLER_RECORD_RIVAL_SWEEP,  4  @ POLER ha ganado todos

@ VAR_RESULT = POLER_RECORD_*; STR_VAR_1 = victorias del jugador,
@ STR_VAR_2 = victorias de POLER, STR_VAR_3 = combates jugados.
Poler_EventScript_GetRecord::
	buffernumberstring STR_VAR_1, VAR_POLER_PLAYER_WINS
	buffernumberstring STR_VAR_2, VAR_POLER_RIVAL_WINS
	copyvar VAR_0x8004, VAR_POLER_PLAYER_WINS
	addvar VAR_0x8004, VAR_POLER_RIVAL_WINS
	buffernumberstring STR_VAR_3, VAR_0x8004
	setvar VAR_RESULT, POLER_RECORD_TIE
	goto_if_eq VAR_POLER_PLAYER_WINS, VAR_POLER_RIVAL_WINS, Poler_EventScript_Return
	goto_if_lt VAR_POLER_PLAYER_WINS, VAR_POLER_RIVAL_WINS, Poler_EventScript_GetRecordRival
	setvar VAR_RESULT, POLER_RECORD_PLAYER_AHEAD
	goto_if_ne VAR_POLER_RIVAL_WINS, 0, Poler_EventScript_Return
	setvar VAR_RESULT, POLER_RECORD_PLAYER_SWEEP
	return
Poler_EventScript_GetRecordRival:
	setvar VAR_RESULT, POLER_RECORD_RIVAL_AHEAD
	goto_if_ne VAR_POLER_PLAYER_WINS, 0, Poler_EventScript_Return
	setvar VAR_RESULT, POLER_RECORD_RIVAL_SWEEP
	return

@ Calcula el marcador y lo comenta (VAR_RESULT queda con POLER_RECORD_*)
Poler_EventScript_SayRecord::
	call Poler_EventScript_GetRecord
	call_if_eq VAR_RESULT, POLER_RECORD_PLAYER_SWEEP, Poler_EventScript_SayPlayerSweep
	call_if_eq VAR_RESULT, POLER_RECORD_PLAYER_AHEAD, Poler_EventScript_SayPlayerAhead
	call_if_eq VAR_RESULT, POLER_RECORD_TIE, Poler_EventScript_SayTie
	call_if_eq VAR_RESULT, POLER_RECORD_RIVAL_AHEAD, Poler_EventScript_SayRivalAhead
	call_if_eq VAR_RESULT, POLER_RECORD_RIVAL_SWEEP, Poler_EventScript_SayRivalSweep
	return
Poler_EventScript_SayPlayerSweep:
	msgbox Poler_Text_Record_PlayerSweep, MSGBOX_DEFAULT
	return
Poler_EventScript_SayPlayerAhead:
	msgbox Poler_Text_Record_PlayerAhead, MSGBOX_DEFAULT
	return
Poler_EventScript_SayTie:
	msgbox Poler_Text_Record_Tie, MSGBOX_DEFAULT
	return
Poler_EventScript_SayRivalAhead:
	msgbox Poler_Text_Record_RivalAhead, MSGBOX_DEFAULT
	return
Poler_EventScript_SayRivalSweep:
	msgbox Poler_Text_Record_RivalSweep, MSGBOX_DEFAULT
	return

@ Tras trainerbattle_earlyrival: VAR_RESULT = TRUE si ha perdido el jugador
Poler_EventScript_CountResult::
	goto_if_eq VAR_RESULT, TRUE, Poler_EventScript_CountRivalWin
	addvar VAR_POLER_PLAYER_WINS, 1
	return
Poler_EventScript_CountRivalWin:
	addvar VAR_POLER_RIVAL_WINS, 1
	return

Poler_EventScript_Rustboro::
	lockall
	clearflag FLAG_HIDE_POLER
	addobject LOCALID_POLER_RUSTBORO
	playbgm MUS_ENCOUNTER_POLER, TRUE
	applymovement LOCALID_POLER_RUSTBORO, Common_Movement_ExclamationMark
	playse SE_PIN
	waitmovement 0
	applymovement LOCALID_POLER_RUSTBORO, Poler_Movement_RUSTBORO_Approach
	waitmovement 0
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	msgbox Poler_Text_Rustboro_Intro, MSGBOX_DEFAULT
	trainerbattle_earlyrival TRAINER_POLER_RUSTBORO, RIVAL_BATTLE_HEAL_AFTER, Poler_Text_Rustboro_Defeat, Poler_Text_Rustboro_Win
	call Poler_EventScript_CountResult
	call_if_eq VAR_RESULT, FALSE, Poler_EventScript_Rustboro_AfterWon
	call_if_eq VAR_RESULT, TRUE, Poler_EventScript_Rustboro_AfterLost
	closemessage
	applymovement LOCALID_POLER_RUSTBORO, Poler_Movement_RUSTBORO_Leave
	waitmovement 0
	removeobject LOCALID_POLER_RUSTBORO
	setflag FLAG_HIDE_POLER
	setvar VAR_POLER_STATE, 2
	fadedefaultbgm
	releaseall
	end

Poler_EventScript_Rustboro_AfterWon:
	msgbox Poler_Text_Rustboro_AfterWon, MSGBOX_DEFAULT
	return

Poler_EventScript_Rustboro_AfterLost:
	msgbox Poler_Text_Rustboro_AfterLost, MSGBOX_DEFAULT
	return

Poler_EventScript_Dewford::
	lockall
	clearflag FLAG_HIDE_POLER
	addobject LOCALID_POLER_DEWFORD
	playbgm MUS_ENCOUNTER_POLER, TRUE
	applymovement LOCALID_POLER_DEWFORD, Common_Movement_ExclamationMark
	playse SE_PIN
	waitmovement 0
	applymovement LOCALID_POLER_DEWFORD, Poler_Movement_DEWFORD_Approach
	waitmovement 0
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterRight
	waitmovement 0
	msgbox Poler_Text_Dewford_Intro, MSGBOX_DEFAULT
	call Poler_EventScript_GetRecord
	call_if_le VAR_RESULT, POLER_RECORD_PLAYER_AHEAD, Poler_EventScript_Dewford_Ahead
	call_if_ge VAR_RESULT, POLER_RECORD_RIVAL_AHEAD, Poler_EventScript_Dewford_Behind
	trainerbattle_earlyrival TRAINER_POLER_DEWFORD, RIVAL_BATTLE_HEAL_AFTER, Poler_Text_Dewford_Defeat, Poler_Text_Dewford_Win
	call Poler_EventScript_CountResult
	call_if_eq VAR_RESULT, FALSE, Poler_EventScript_Dewford_AfterWon
	call_if_eq VAR_RESULT, TRUE, Poler_EventScript_Dewford_AfterLost
	closemessage
	applymovement LOCALID_POLER_DEWFORD, Poler_Movement_DEWFORD_Leave
	waitmovement 0
	removeobject LOCALID_POLER_DEWFORD
	setflag FLAG_HIDE_POLER
	setvar VAR_POLER_STATE, 4
	fadedefaultbgm
	releaseall
	end

Poler_EventScript_Dewford_Ahead:
	msgbox Poler_Text_Dewford_Ahead, MSGBOX_DEFAULT
	return

Poler_EventScript_Dewford_Behind:
	msgbox Poler_Text_Dewford_Behind, MSGBOX_DEFAULT
	return

Poler_EventScript_Dewford_AfterWon:
	msgbox Poler_Text_Dewford_AfterWon, MSGBOX_DEFAULT
	return

Poler_EventScript_Dewford_AfterLost:
	msgbox Poler_Text_Dewford_AfterLost, MSGBOX_DEFAULT
	return

Poler_EventScript_Mauville::
	lockall
	clearflag FLAG_HIDE_POLER
	addobject LOCALID_POLER_MAUVILLE
	playbgm MUS_ENCOUNTER_POLER, TRUE
	applymovement LOCALID_POLER_MAUVILLE, Common_Movement_ExclamationMark
	playse SE_PIN
	waitmovement 0
	applymovement LOCALID_POLER_MAUVILLE, Poler_Movement_MAUVILLE_Approach
	waitmovement 0
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	msgbox Poler_Text_Mauville_Intro, MSGBOX_DEFAULT
	call Poler_EventScript_SayRecord
	call_if_le VAR_RESULT, POLER_RECORD_PLAYER_AHEAD, Poler_EventScript_Mauville_Ahead
	call_if_eq VAR_RESULT, POLER_RECORD_TIE, Poler_EventScript_Mauville_Tie
	call_if_ge VAR_RESULT, POLER_RECORD_RIVAL_AHEAD, Poler_EventScript_Mauville_Behind
	trainerbattle_earlyrival TRAINER_POLER_MAUVILLE, RIVAL_BATTLE_HEAL_AFTER, Poler_Text_Mauville_Defeat, Poler_Text_Mauville_Win
	call Poler_EventScript_CountResult
	call_if_eq VAR_RESULT, FALSE, Poler_EventScript_Mauville_AfterWon
	call_if_eq VAR_RESULT, TRUE, Poler_EventScript_Mauville_AfterLost
	closemessage
	applymovement LOCALID_POLER_MAUVILLE, Poler_Movement_MAUVILLE_Leave
	waitmovement 0
	removeobject LOCALID_POLER_MAUVILLE
	setflag FLAG_HIDE_POLER
	setvar VAR_POLER_STATE, 6
	fadedefaultbgm
	releaseall
	end

Poler_EventScript_Mauville_Ahead:
	msgbox Poler_Text_Mauville_Ahead, MSGBOX_DEFAULT
	return

Poler_EventScript_Mauville_Tie:
	msgbox Poler_Text_Mauville_Tie, MSGBOX_DEFAULT
	return

Poler_EventScript_Mauville_Behind:
	msgbox Poler_Text_Mauville_Behind, MSGBOX_DEFAULT
	return

Poler_EventScript_Mauville_AfterWon:
	msgbox Poler_Text_Mauville_AfterWon, MSGBOX_DEFAULT
	return

Poler_EventScript_Mauville_AfterLost:
	msgbox Poler_Text_Mauville_AfterLost, MSGBOX_DEFAULT
	return

Poler_EventScript_Lavaridge::
	lockall
	clearflag FLAG_HIDE_POLER
	addobject LOCALID_POLER_LAVARIDGE
	playbgm MUS_ENCOUNTER_POLER, TRUE
	applymovement LOCALID_POLER_LAVARIDGE, Common_Movement_ExclamationMark
	playse SE_PIN
	waitmovement 0
	applymovement LOCALID_POLER_LAVARIDGE, Poler_Movement_LAVARIDGE_Approach
	waitmovement 0
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	msgbox Poler_Text_Lavaridge_Intro, MSGBOX_DEFAULT
	call Poler_EventScript_SayRecord
	call_if_le VAR_RESULT, POLER_RECORD_PLAYER_AHEAD, Poler_EventScript_Lavaridge_Ahead
	call_if_eq VAR_RESULT, POLER_RECORD_TIE, Poler_EventScript_Lavaridge_Tie
	call_if_ge VAR_RESULT, POLER_RECORD_RIVAL_AHEAD, Poler_EventScript_Lavaridge_Behind
	trainerbattle_earlyrival TRAINER_POLER_LAVARIDGE, RIVAL_BATTLE_HEAL_AFTER, Poler_Text_Lavaridge_Defeat, Poler_Text_Lavaridge_Win
	call Poler_EventScript_CountResult
	call_if_eq VAR_RESULT, FALSE, Poler_EventScript_Lavaridge_AfterWon
	call_if_eq VAR_RESULT, TRUE, Poler_EventScript_Lavaridge_AfterLost
	closemessage
	applymovement LOCALID_POLER_LAVARIDGE, Poler_Movement_LAVARIDGE_Leave
	waitmovement 0
	removeobject LOCALID_POLER_LAVARIDGE
	setflag FLAG_HIDE_POLER
	setvar VAR_POLER_STATE, 8
	fadedefaultbgm
	releaseall
	end

Poler_EventScript_Lavaridge_Ahead:
	msgbox Poler_Text_Lavaridge_Ahead, MSGBOX_DEFAULT
	return

Poler_EventScript_Lavaridge_Tie:
	msgbox Poler_Text_Lavaridge_Tie, MSGBOX_DEFAULT
	return

Poler_EventScript_Lavaridge_Behind:
	msgbox Poler_Text_Lavaridge_Behind, MSGBOX_DEFAULT
	return

Poler_EventScript_Lavaridge_AfterWon:
	msgbox Poler_Text_Lavaridge_AfterWon, MSGBOX_DEFAULT
	return

Poler_EventScript_Lavaridge_AfterLost:
	msgbox Poler_Text_Lavaridge_AfterLost, MSGBOX_DEFAULT
	return

Poler_EventScript_Petalburg::
	lockall
	clearflag FLAG_HIDE_POLER
	addobject LOCALID_POLER_PETALBURG
	playbgm MUS_ENCOUNTER_POLER, TRUE
	applymovement LOCALID_POLER_PETALBURG, Common_Movement_ExclamationMark
	playse SE_PIN
	waitmovement 0
	applymovement LOCALID_POLER_PETALBURG, Poler_Movement_PETALBURG_Approach
	waitmovement 0
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	msgbox Poler_Text_Petalburg_Intro, MSGBOX_DEFAULT
	call Poler_EventScript_SayRecord
	call_if_le VAR_RESULT, POLER_RECORD_PLAYER_AHEAD, Poler_EventScript_Petalburg_Ahead
	call_if_eq VAR_RESULT, POLER_RECORD_TIE, Poler_EventScript_Petalburg_Tie
	call_if_ge VAR_RESULT, POLER_RECORD_RIVAL_AHEAD, Poler_EventScript_Petalburg_Behind
	trainerbattle_earlyrival TRAINER_POLER_PETALBURG, RIVAL_BATTLE_HEAL_AFTER, Poler_Text_Petalburg_Defeat, Poler_Text_Petalburg_Win
	call Poler_EventScript_CountResult
	call_if_eq VAR_RESULT, FALSE, Poler_EventScript_Petalburg_AfterWon
	call_if_eq VAR_RESULT, TRUE, Poler_EventScript_Petalburg_AfterLost
	closemessage
	applymovement LOCALID_POLER_PETALBURG, Poler_Movement_PETALBURG_Leave
	waitmovement 0
	removeobject LOCALID_POLER_PETALBURG
	setflag FLAG_HIDE_POLER
	setvar VAR_POLER_STATE, 10
	fadedefaultbgm
	releaseall
	end

Poler_EventScript_Petalburg_Ahead:
	msgbox Poler_Text_Petalburg_Ahead, MSGBOX_DEFAULT
	return

Poler_EventScript_Petalburg_Tie:
	msgbox Poler_Text_Petalburg_Tie, MSGBOX_DEFAULT
	return

Poler_EventScript_Petalburg_Behind:
	msgbox Poler_Text_Petalburg_Behind, MSGBOX_DEFAULT
	return

Poler_EventScript_Petalburg_AfterWon:
	msgbox Poler_Text_Petalburg_AfterWon, MSGBOX_DEFAULT
	return

Poler_EventScript_Petalburg_AfterLost:
	msgbox Poler_Text_Petalburg_AfterLost, MSGBOX_DEFAULT
	return

Poler_EventScript_Fortree::
	lockall
	clearflag FLAG_HIDE_POLER
	addobject LOCALID_POLER_FORTREE
	playbgm MUS_ENCOUNTER_POLER, TRUE
	applymovement LOCALID_POLER_FORTREE, Common_Movement_ExclamationMark
	playse SE_PIN
	waitmovement 0
	applymovement LOCALID_POLER_FORTREE, Poler_Movement_FORTREE_Approach
	waitmovement 0
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterRight
	waitmovement 0
	msgbox Poler_Text_Fortree_Intro, MSGBOX_DEFAULT
	call Poler_EventScript_SayRecord
	call_if_le VAR_RESULT, POLER_RECORD_PLAYER_AHEAD, Poler_EventScript_Fortree_Ahead
	call_if_eq VAR_RESULT, POLER_RECORD_TIE, Poler_EventScript_Fortree_Tie
	call_if_ge VAR_RESULT, POLER_RECORD_RIVAL_AHEAD, Poler_EventScript_Fortree_Behind
	trainerbattle_earlyrival TRAINER_POLER_FORTREE, RIVAL_BATTLE_HEAL_AFTER, Poler_Text_Fortree_Defeat, Poler_Text_Fortree_Win
	call Poler_EventScript_CountResult
	call_if_eq VAR_RESULT, FALSE, Poler_EventScript_Fortree_AfterWon
	call_if_eq VAR_RESULT, TRUE, Poler_EventScript_Fortree_AfterLost
	closemessage
	applymovement LOCALID_POLER_FORTREE, Poler_Movement_FORTREE_Leave
	waitmovement 0
	removeobject LOCALID_POLER_FORTREE
	setflag FLAG_HIDE_POLER
	setvar VAR_POLER_STATE, 12
	fadedefaultbgm
	releaseall
	end

Poler_EventScript_Fortree_Ahead:
	msgbox Poler_Text_Fortree_Ahead, MSGBOX_DEFAULT
	return

Poler_EventScript_Fortree_Tie:
	msgbox Poler_Text_Fortree_Tie, MSGBOX_DEFAULT
	return

Poler_EventScript_Fortree_Behind:
	msgbox Poler_Text_Fortree_Behind, MSGBOX_DEFAULT
	return

Poler_EventScript_Fortree_AfterWon:
	msgbox Poler_Text_Fortree_AfterWon, MSGBOX_DEFAULT
	return

Poler_EventScript_Fortree_AfterLost:
	msgbox Poler_Text_Fortree_AfterLost, MSGBOX_DEFAULT
	return

Poler_EventScript_Mossdeep::
	lockall
	clearflag FLAG_HIDE_POLER
	addobject LOCALID_POLER_MOSSDEEP
	playbgm MUS_ENCOUNTER_POLER, TRUE
	applymovement LOCALID_POLER_MOSSDEEP, Common_Movement_ExclamationMark
	playse SE_PIN
	waitmovement 0
	applymovement LOCALID_POLER_MOSSDEEP, Poler_Movement_MOSSDEEP_Approach
	waitmovement 0
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterLeft
	waitmovement 0
	msgbox Poler_Text_Mossdeep_Intro, MSGBOX_DEFAULT
	call Poler_EventScript_SayRecord
	call_if_le VAR_RESULT, POLER_RECORD_PLAYER_AHEAD, Poler_EventScript_Mossdeep_Ahead
	call_if_eq VAR_RESULT, POLER_RECORD_TIE, Poler_EventScript_Mossdeep_Tie
	call_if_ge VAR_RESULT, POLER_RECORD_RIVAL_AHEAD, Poler_EventScript_Mossdeep_Behind
	trainerbattle_earlyrival TRAINER_POLER_MOSSDEEP, RIVAL_BATTLE_HEAL_AFTER, Poler_Text_Mossdeep_Defeat, Poler_Text_Mossdeep_Win
	call Poler_EventScript_CountResult
	call_if_eq VAR_RESULT, FALSE, Poler_EventScript_Mossdeep_AfterWon
	call_if_eq VAR_RESULT, TRUE, Poler_EventScript_Mossdeep_AfterLost
	closemessage
	applymovement LOCALID_POLER_MOSSDEEP, Poler_Movement_MOSSDEEP_Leave
	waitmovement 0
	removeobject LOCALID_POLER_MOSSDEEP
	setflag FLAG_HIDE_POLER
	setvar VAR_POLER_STATE, 14
	fadedefaultbgm
	releaseall
	end

Poler_EventScript_Mossdeep_Ahead:
	msgbox Poler_Text_Mossdeep_Ahead, MSGBOX_DEFAULT
	return

Poler_EventScript_Mossdeep_Tie:
	msgbox Poler_Text_Mossdeep_Tie, MSGBOX_DEFAULT
	return

Poler_EventScript_Mossdeep_Behind:
	msgbox Poler_Text_Mossdeep_Behind, MSGBOX_DEFAULT
	return

Poler_EventScript_Mossdeep_AfterWon:
	msgbox Poler_Text_Mossdeep_AfterWon, MSGBOX_DEFAULT
	return

Poler_EventScript_Mossdeep_AfterLost:
	msgbox Poler_Text_Mossdeep_AfterLost, MSGBOX_DEFAULT
	return

Poler_EventScript_Sootopolis::
	lockall
	clearflag FLAG_HIDE_POLER
	addobject LOCALID_POLER_SOOTOPOLIS
	playbgm MUS_ENCOUNTER_POLER, TRUE
	applymovement LOCALID_POLER_SOOTOPOLIS, Common_Movement_ExclamationMark
	playse SE_PIN
	waitmovement 0
	applymovement LOCALID_POLER_SOOTOPOLIS, Poler_Movement_SOOTOPOLIS_Approach
	waitmovement 0
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	msgbox Poler_Text_Sootopolis_Intro, MSGBOX_DEFAULT
	call Poler_EventScript_SayRecord
	call_if_le VAR_RESULT, POLER_RECORD_PLAYER_AHEAD, Poler_EventScript_Sootopolis_Ahead
	call_if_eq VAR_RESULT, POLER_RECORD_TIE, Poler_EventScript_Sootopolis_Tie
	call_if_ge VAR_RESULT, POLER_RECORD_RIVAL_AHEAD, Poler_EventScript_Sootopolis_Behind
	trainerbattle_earlyrival TRAINER_POLER_SOOTOPOLIS, RIVAL_BATTLE_HEAL_AFTER, Poler_Text_Sootopolis_Defeat, Poler_Text_Sootopolis_Win
	call Poler_EventScript_CountResult
	call_if_eq VAR_RESULT, FALSE, Poler_EventScript_Sootopolis_AfterWon
	call_if_eq VAR_RESULT, TRUE, Poler_EventScript_Sootopolis_AfterLost
	closemessage
	applymovement LOCALID_POLER_SOOTOPOLIS, Poler_Movement_SOOTOPOLIS_Leave
	waitmovement 0
	removeobject LOCALID_POLER_SOOTOPOLIS
	setflag FLAG_HIDE_POLER
	setvar VAR_POLER_STATE, 16
	fadedefaultbgm
	releaseall
	end

Poler_EventScript_Sootopolis_Ahead:
	msgbox Poler_Text_Sootopolis_Ahead, MSGBOX_DEFAULT
	return

Poler_EventScript_Sootopolis_Tie:
	msgbox Poler_Text_Sootopolis_Tie, MSGBOX_DEFAULT
	return

Poler_EventScript_Sootopolis_Behind:
	msgbox Poler_Text_Sootopolis_Behind, MSGBOX_DEFAULT
	return

Poler_EventScript_Sootopolis_AfterWon:
	msgbox Poler_Text_Sootopolis_AfterWon, MSGBOX_DEFAULT
	return

Poler_EventScript_Sootopolis_AfterLost:
	msgbox Poler_Text_Sootopolis_AfterLost, MSGBOX_DEFAULT
	return

Poler_EventScript_VictoryRoad::
	lockall
	clearflag FLAG_HIDE_POLER
	addobject LOCALID_POLER_VICTORY_ROAD
	playbgm MUS_ENCOUNTER_POLER, TRUE
	applymovement LOCALID_POLER_VICTORY_ROAD, Common_Movement_ExclamationMark
	playse SE_PIN
	waitmovement 0
	applymovement LOCALID_POLER_VICTORY_ROAD, Poler_Movement_VICTORY_ROAD_Approach
	waitmovement 0
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterRight
	waitmovement 0
	msgbox Poler_Text_VictoryRoad_Intro, MSGBOX_DEFAULT
	call Poler_EventScript_SayRecord
	call_if_le VAR_RESULT, POLER_RECORD_PLAYER_AHEAD, Poler_EventScript_VictoryRoad_Ahead
	call_if_eq VAR_RESULT, POLER_RECORD_TIE, Poler_EventScript_VictoryRoad_Tie
	call_if_ge VAR_RESULT, POLER_RECORD_RIVAL_AHEAD, Poler_EventScript_VictoryRoad_Behind
	trainerbattle_earlyrival TRAINER_POLER_VICTORY_ROAD, RIVAL_BATTLE_HEAL_AFTER, Poler_Text_VictoryRoad_Defeat, Poler_Text_VictoryRoad_Win
	call Poler_EventScript_CountResult
	call_if_eq VAR_RESULT, FALSE, Poler_EventScript_VictoryRoad_AfterWon
	call_if_eq VAR_RESULT, TRUE, Poler_EventScript_VictoryRoad_AfterLost
	closemessage
	applymovement LOCALID_POLER_VICTORY_ROAD, Poler_Movement_VICTORY_ROAD_Leave
	waitmovement 0
	removeobject LOCALID_POLER_VICTORY_ROAD
	setflag FLAG_HIDE_POLER
	setvar VAR_POLER_STATE, 18
	fadedefaultbgm
	releaseall
	end

Poler_EventScript_VictoryRoad_Ahead:
	msgbox Poler_Text_VictoryRoad_Ahead, MSGBOX_DEFAULT
	return

Poler_EventScript_VictoryRoad_Tie:
	msgbox Poler_Text_VictoryRoad_Tie, MSGBOX_DEFAULT
	return

Poler_EventScript_VictoryRoad_Behind:
	msgbox Poler_Text_VictoryRoad_Behind, MSGBOX_DEFAULT
	return

Poler_EventScript_VictoryRoad_AfterWon:
	msgbox Poler_Text_VictoryRoad_AfterWon, MSGBOX_DEFAULT
	return

Poler_EventScript_VictoryRoad_AfterLost:
	msgbox Poler_Text_VictoryRoad_AfterLost, MSGBOX_DEFAULT
	return

@ Llamado desde MossdeepCity_OnTransition
Poler_EventScript_MossdeepCheckPostgame::
	goto_if_unset FLAG_SYS_GAME_CLEAR, Poler_EventScript_Return
	goto_if_ne VAR_POLER_STATE, 18, Poler_EventScript_Return
	clearflag FLAG_HIDE_POLER_POSTGAME
Poler_EventScript_Return:
	return

@ El último combate: lo que dice depende de quién ha ganado más
Poler_EventScript_Postgame::
	lock
	faceplayer
	playbgm MUS_ENCOUNTER_POLER, TRUE
	msgbox Poler_Text_Postgame_Intro, MSGBOX_DEFAULT
	call Poler_EventScript_GetRecord
	call_if_eq VAR_RESULT, POLER_RECORD_PLAYER_SWEEP, Poler_EventScript_Postgame_PlayerSweep
	call_if_eq VAR_RESULT, POLER_RECORD_PLAYER_AHEAD, Poler_EventScript_Postgame_PlayerAhead
	call_if_eq VAR_RESULT, POLER_RECORD_TIE, Poler_EventScript_Postgame_PlayerAhead
	call_if_eq VAR_RESULT, POLER_RECORD_RIVAL_AHEAD, Poler_EventScript_Postgame_RivalAhead
	call_if_eq VAR_RESULT, POLER_RECORD_RIVAL_SWEEP, Poler_EventScript_Postgame_RivalSweep
	trainerbattle_earlyrival TRAINER_POLER_POSTGAME, RIVAL_BATTLE_HEAL_AFTER, Poler_Text_Postgame_Defeat, Poler_Text_Postgame_Win
	call Poler_EventScript_CountResult
	call Gimmick_EventScript_PolerGiveDynamaxBand
	call Poler_EventScript_GetRecord
	call_if_le VAR_RESULT, POLER_RECORD_PLAYER_AHEAD, Poler_EventScript_Final_PlayerMore
	call_if_eq VAR_RESULT, POLER_RECORD_TIE, Poler_EventScript_Final_Tie
	call_if_ge VAR_RESULT, POLER_RECORD_RIVAL_AHEAD, Poler_EventScript_Final_RivalMore
	closemessage
	applymovement LOCALID_POLER_POSTGAME, Poler_Movement_Postgame_Leave
	waitmovement 0
	removeobject LOCALID_POLER_POSTGAME
	setvar VAR_POLER_STATE, 20
	fadedefaultbgm
	release
	end

Poler_EventScript_Postgame_PlayerSweep:
	msgbox Poler_Text_Postgame_PlayerSweep, MSGBOX_DEFAULT
	return

Poler_EventScript_Postgame_PlayerAhead:
	msgbox Poler_Text_Postgame_PlayerAhead, MSGBOX_DEFAULT
	return

Poler_EventScript_Postgame_RivalAhead:
	msgbox Poler_Text_Postgame_RivalAhead, MSGBOX_DEFAULT
	return

Poler_EventScript_Postgame_RivalSweep:
	msgbox Poler_Text_Postgame_RivalSweep, MSGBOX_DEFAULT
	return

Poler_EventScript_Final_PlayerMore:
	msgbox Poler_Text_Final_PlayerMore, MSGBOX_DEFAULT
	return

Poler_EventScript_Final_Tie:
	msgbox Poler_Text_Final_Tie, MSGBOX_DEFAULT
	return

Poler_EventScript_Final_RivalMore:
	msgbox Poler_Text_Final_RivalMore, MSGBOX_DEFAULT
	return

Poler_Movement_Postgame_Leave:
	walk_left
	walk_up
	set_invisible
	step_end

Poler_Movement_RUSTBORO_Approach:
	walk_up
	walk_up
	step_end

Poler_Movement_RUSTBORO_Leave:
	walk_down
	walk_down
	walk_down
	step_end

Poler_Movement_DEWFORD_Approach:
	walk_left
	walk_left
	step_end

Poler_Movement_DEWFORD_Leave:
	walk_right
	walk_right
	walk_down
	step_end

Poler_Movement_MAUVILLE_Approach:
	walk_up
	walk_up
	step_end

Poler_Movement_MAUVILLE_Leave:
	walk_down
	walk_down
	walk_down
	step_end

Poler_Movement_LAVARIDGE_Approach:
	walk_up
	step_end

Poler_Movement_LAVARIDGE_Leave:
	walk_right
	walk_right
	walk_right
	walk_right
	step_end

Poler_Movement_PETALBURG_Approach:
	walk_up
	walk_up
	step_end

Poler_Movement_PETALBURG_Leave:
	walk_down
	walk_down
	walk_down
	step_end

Poler_Movement_FORTREE_Approach:
	walk_left
	walk_left
	step_end

Poler_Movement_FORTREE_Leave:
	walk_right
	walk_right
	step_end

Poler_Movement_MOSSDEEP_Approach:
	walk_right
	walk_right
	walk_right
	step_end

Poler_Movement_MOSSDEEP_Leave:
	walk_left
	walk_left
	walk_left
	step_end

Poler_Movement_SOOTOPOLIS_Approach:
	walk_up
	walk_up
	step_end

Poler_Movement_SOOTOPOLIS_Leave:
	walk_down
	walk_down
	walk_down
	step_end

Poler_Movement_VICTORY_ROAD_Approach:
	walk_left
	walk_left
	step_end

Poler_Movement_VICTORY_ROAD_Leave:
	walk_right
	walk_right
	walk_right
	step_end

Poler_Text_Record_PlayerSweep:
	.string "Llevamos {STR_VAR_3} combates y aún\n"
	.string "no te he ganado ninguno.\p"
	.string "...Eso se acaba hoy.$"

Poler_Text_Record_PlayerAhead:
	.string "Marcador: tú {STR_VAR_1}, yo {STR_VAR_2}.\n"
	.string "Vas por delante... de momento.$"

Poler_Text_Record_Tie:
	.string "Marcador: tú {STR_VAR_1}, yo {STR_VAR_2}.\n"
	.string "¡Empate! Este combate desempata.$"

Poler_Text_Record_RivalAhead:
	.string "Marcador: tú {STR_VAR_1}, yo {STR_VAR_2}.\n"
	.string "¡Voy ganando yo!$"

Poler_Text_Record_RivalSweep:
	.string "{STR_VAR_3} combates, {STR_VAR_3} victorias\n"
	.string "mías. ¿Vas a dejar que siga así?$"

Poler_Text_Rustboro_Intro:
	.string "???: ¡Eh, tú! Sí, tú. Acabas de salir\n"
	.string "del gimnasio, ¿no?\p"
	.string "¡Así que también has vencido a\n"
	.string "PETRA! Yo lo hice ayer.\p"
	.string "¿Mi nombre? Eso da igual...\n"
	.string "Por ahora.\p"
	.string "¿Ves a mi BELDUM? Es variocolor.\n"
	.string "Me lo regaló alguien muy fuerte.\p"
	.string "¡Veamos si estás a mi altura!$"

Poler_Text_Rustboro_Defeat:
	.string "¡Vaya! No esperaba perder\n"
	.string "tan pronto.$"

Poler_Text_Rustboro_Win:
	.string "¡Ja! Aún te queda camino.$"

Poler_Text_Rustboro_AfterWon:
	.string "???: Tienes talento, lo admito.\p"
	.string "...Oye, ¿has visto a esos tipos\n"
	.string "con pañuelos azules cerca de\l"
	.string "DEVON? Me dan mala espina.\p"
	.string "¡La próxima vez no perderé!$"

Poler_Text_Rustboro_AfterLost:
	.string "???: No te desanimes. BELDUM y yo\n"
	.string "llevamos mucho entrenando.\p"
	.string "...Oye, ¿has visto a esos tipos\n"
	.string "con pañuelos azules cerca de\l"
	.string "DEVON? Me dan mala espina.\p"
	.string "Entrena un poco más y búscame.\n"
	.string "¡Te estaré esperando!$"

Poler_Text_Dewford_Intro:
	.string "???: ¡Te encontré! Sabía que vendrías\n"
	.string "a por la medalla de MARCIAL.\p"
	.string "Por cierto, te llamas {PLAYER},\n"
	.string "¿verdad? Me lo dijo el guía.\p"
	.string "¡Mira! Mi BELDUM evolucionó en\n"
	.string "METANG antes de lo normal.\p"
	.string "Dicen que nunca se había visto\n"
	.string "nada igual.$"

Poler_Text_Dewford_Ahead:
	.string "En FÉRRICA me ganaste, pero con\n"
	.string "METANG será distinto. ¡Revancha!$"

Poler_Text_Dewford_Behind:
	.string "En FÉRRICA te gané yo. ¿Has\n"
	.string "entrenado algo desde entonces?\p"
	.string "¡Demuéstramelo!$"

Poler_Text_Dewford_Defeat:
	.string "Ni siquiera con METANG...\n"
	.string "¡Grr!$"

Poler_Text_Dewford_Win:
	.string "¡METANG es imparable!$"

Poler_Text_Dewford_AfterWon:
	.string "???: Busco a un entrenador que viaja\n"
	.string "por HOENN buscando piedras raras.\p"
	.string "Pelo plateado, traje elegante...\n"
	.string "Si lo ves, dile que voy a por él.\p"
	.string "¡Hasta la próxima, {PLAYER}!$"

Poler_Text_Dewford_AfterLost:
	.string "???: Busco a un entrenador que viaja\n"
	.string "por HOENN buscando piedras raras.\p"
	.string "Pelo plateado, traje elegante...\n"
	.string "Él sí que sería un rival a mi\l"
	.string "altura.\p"
	.string "No te lo tomes a mal, {PLAYER}.\n"
	.string "¡Hasta la próxima!$"

Poler_Text_Mauville_Intro:
	.string "???: ¡{PLAYER}! Te he visto ganarle\n"
	.string "a ERICO. ¡Impresionante!\p"
	.string "¿Te has enterado? El EQUIPO AQUA\n"
	.string "y el EQUIPO MAGMA se pelearon\l"
	.string "en el MUSEO OCEÁNICO.\p"
	.string "Si me los cruzo, les daré una\n"
	.string "lección. Pero antes...$"

Poler_Text_Mauville_Ahead:
	.string "¡Hoy me toca ganar a mí!\n"
	.string "¡Calentemos con un combate!$"

Poler_Text_Mauville_Tie:
	.string "¡Calentemos con un combate!$"

Poler_Text_Mauville_Behind:
	.string "¿Quieres recortar distancias?\n"
	.string "¡Inténtalo!$"

Poler_Text_Mauville_Defeat:
	.string "¿Cómo lo haces?$"

Poler_Text_Mauville_Win:
	.string "¡Buen calentamiento!$"

Poler_Text_Mauville_AfterWon:
	.string "???: Me voy al desierto de la\n"
	.string "RUTA 111. Dicen que allí\l"
	.string "entrenan los mejores.\p"
	.string "¡La próxima vez no te será\n"
	.string "tan fácil!$"

Poler_Text_Mauville_AfterLost:
	.string "???: Me voy al desierto de la\n"
	.string "RUTA 111. Dicen que allí\l"
	.string "entrenan los mejores.\p"
	.string "Tú deberías hacer lo mismo.\n"
	.string "¡No te quedes atrás!$"

Poler_Text_Lavaridge_Intro:
	.string "???: ¡{PLAYER}! Me han contado que\n"
	.string "frenaste al EQUIPO MAGMA en el\l"
	.string "MONTE CENIZO.\p"
	.string "...Yo también subí. Pero llegué\n"
	.string "tarde.\p"
	.string "No volverá a pasar. He entrenado\n"
	.string "sin descanso.$"

Poler_Text_Lavaridge_Ahead:
	.string "¡Demuéstrame que sigues siendo\n"
	.string "más fuerte que yo!$"

Poler_Text_Lavaridge_Tie:
	.string "¡Veamos quién de los dos ha\n"
	.string "entrenado más!$"

Poler_Text_Lavaridge_Behind:
	.string "Aunque, por lo que veo, el que\n"
	.string "tiene que entrenar eres tú.\p"
	.string "¡En guardia!$"

Poler_Text_Lavaridge_Defeat:
	.string "Ugh... ¡Un paso por detrás!$"

Poler_Text_Lavaridge_Win:
	.string "¡El entrenamiento da sus frutos!$"

Poler_Text_Lavaridge_AfterWon:
	.string "???: Siguiente parada: CIUDAD\n"
	.string "PETALIA. El líder es tu padre,\l"
	.string "¿verdad?\p"
	.string "¡Suerte! La vas a necesitar.$"

Poler_Text_Lavaridge_AfterLost:
	.string "???: Siguiente parada: CIUDAD\n"
	.string "PETALIA. El líder es tu padre,\l"
	.string "¿verdad?\p"
	.string "Si no puedes conmigo, con él lo\n"
	.string "vas a tener difícil. ¡Ánimo!$"

Poler_Text_Petalburg_Intro:
	.string "???: ¡Has vencido a tu propio padre!\n"
	.string "Eso sí que es fuerza.\p"
	.string "¿Y sabes qué? ¡Mi METANG acaba\n"
	.string "de evolucionar!\p"
	.string "¡Un METAGROSS variocolor a estos\n"
	.string "niveles! Ni quien me lo regaló\l"
	.string "se lo creería.$"

Poler_Text_Petalburg_Ahead:
	.string "¡Ahora sí que voy a ganarte!$"

Poler_Text_Petalburg_Tie:
	.string "¡Con él voy a ponerme por\n"
	.string "delante en el marcador!$"

Poler_Text_Petalburg_Behind:
	.string "Si ya te costaba antes...\n"
	.string "¡prepárate!$"

Poler_Text_Petalburg_Defeat:
	.string "Ni con METAGROSS...$"

Poler_Text_Petalburg_Win:
	.string "¡METAGROSS, eres el mejor!$"

Poler_Text_Petalburg_AfterWon:
	.string "???: Tengo que entender por qué\n"
	.string "pierdo contra ti.\p"
	.string "¡Nos vemos en el camino,\n"
	.string "{PLAYER}!$"

Poler_Text_Petalburg_AfterLost:
	.string "???: Tu padre estaría orgulloso de\n"
	.string "ti... pero hoy gano yo.\p"
	.string "¡Nos vemos en el camino,\n"
	.string "{PLAYER}!$"

Poler_Text_Fortree_Intro:
	.string "???: ¡Por fin te alcanzo!\p"
	.string "¿Supiste lo del INSTITUTO\n"
	.string "METEOROLÓGICO? El EQUIPO AQUA\l"
	.string "lo asaltó.\p"
	.string "¿Qué buscarán esos dos equipos?\n"
	.string "No me gusta nada...$"

Poler_Text_Fortree_Ahead:
	.string "¡Pero lo primero es lo primero!\n"
	.string "Hoy recorto distancias. ¡Combate!$"

Poler_Text_Fortree_Tie:
	.string "¡Pero lo primero es lo primero!\n"
	.string "¡Combate!$"

Poler_Text_Fortree_Behind:
	.string "¡Pero lo primero es lo primero!\n"
	.string "A ver si hoy me plantas cara.$"

Poler_Text_Fortree_Defeat:
	.string "¡Increíble!$"

Poler_Text_Fortree_Win:
	.string "¡Así se hace, METAGROSS!$"

Poler_Text_Fortree_AfterWon:
	.string "???: Dicen que el EQUIPO AQUA va\n"
	.string "hacia el MONTE PÍRICO.\p"
	.string "Ten cuidado, {PLAYER}.$"

Poler_Text_Fortree_AfterLost:
	.string "???: Dicen que el EQUIPO AQUA va\n"
	.string "hacia el MONTE PÍRICO.\p"
	.string "Si te los encuentras, no pierdas\n"
	.string "como hoy. Ten cuidado, {PLAYER}.$"

Poler_Text_Mossdeep_Intro:
	.string "???: ¡Te doy la bienvenida a CIUDAD\n"
	.string "ALGARIA, mi ciudad natal!\p"
	.string "Aquí creció mi mejor amigo,\n"
	.string "ADRIAN. Él me animó a hacerme\l"
	.string "entrenador.\p"
	.string "Y antes de irse lejos me regaló\n"
	.string "a BELDUM. ¡Se lo debo todo!$"

Poler_Text_Mossdeep_Ahead:
	.string "¡Quiero que ADRIAN se entere de\n"
	.string "cuánto hemos crecido! Y de que\l"
	.string "por fin te gano.\p"
	.string "¡En guardia!$"

Poler_Text_Mossdeep_Tie:
	.string "¡Quiero que ADRIAN se entere de\n"
	.string "cuánto hemos crecido!\p"
	.string "¡En guardia!$"

Poler_Text_Mossdeep_Behind:
	.string "¡Quiero que ADRIAN se entere de\n"
	.string "cómo vuelvo a ganarte en mi\l"
	.string "ciudad!\p"
	.string "¡En guardia!$"

Poler_Text_Mossdeep_Defeat:
	.string "ADRIAN... algún día te\n"
	.string "alcanzaré. Y a ti también.$"

Poler_Text_Mossdeep_Win:
	.string "¡En casa no pierdo!$"

Poler_Text_Mossdeep_AfterWon:
	.string "???: Oye, el EQUIPO MAGMA anda por\n"
	.string "la isla. Creo que van a por el\l"
	.string "CENTRO ESPACIAL.\p"
	.string "¡Si pasa algo, ahí estaré!$"

Poler_Text_Mossdeep_AfterLost:
	.string "???: ¡Ojalá ADRIAN lo hubiera\n"
	.string "visto!\p"
	.string "Oye, el EQUIPO MAGMA anda por\n"
	.string "la isla. Creo que van a por el\l"
	.string "CENTRO ESPACIAL.\p"
	.string "¡Si pasa algo, ahí estaré!$"

Poler_Text_Sootopolis_Intro:
	.string "???: ¡{PLAYER}! Lo de GROUDON y\n"
	.string "KYOGRE... ¡Lo vi todo desde\l"
	.string "lo alto del cráter!\p"
	.string "Y ahora, ¡ocho medallas los dos!$"

Poler_Text_Sootopolis_Ahead:
	.string "Me has ganado más veces, pero\n"
	.string "este es el combate que cuenta.\p"
	.string "¡Nuestro combate más importante\n"
	.string "hasta ahora!$"

Poler_Text_Sootopolis_Tie:
	.string "Empatados y con ocho medallas...\n"
	.string "¡Nuestro combate más importante\l"
	.string "hasta ahora!$"

Poler_Text_Sootopolis_Behind:
	.string "Voy por delante, y no pienso\n"
	.string "soltar la ventaja.\p"
	.string "¡Nuestro combate más importante\n"
	.string "hasta ahora!$"

Poler_Text_Sootopolis_Defeat:
	.string "...Has ganado.$"

Poler_Text_Sootopolis_Win:
	.string "¡Sí! ¡Este era el importante!$"

Poler_Text_Sootopolis_AfterWon:
	.string "???: ¡Nos vemos en la CALLE VICTORIA!\p"
	.string "Allí te contaré algo que te he\n"
	.string "estado ocultando...$"

Poler_Text_Sootopolis_AfterLost:
	.string "???: ¡Nos vemos en la CALLE VICTORIA!\p"
	.string "Allí te contaré algo que te he\n"
	.string "estado ocultando... si llegas.$"

Poler_Text_VictoryRoad_Intro:
	.string "POLER: ¡{PLAYER}! Te estaba esperando.\p"
	.string "¿Recuerdas que nunca te dije\n"
	.string "mi nombre?\p"
	.string "Quería ganármelo antes de\n"
	.string "decírtelo... pero ya no puedo\l"
	.string "esperar más.\p"
	.string "Me llamo POLER. Y este es nuestro\n"
	.string "último combate antes de la LIGA.$"

Poler_Text_VictoryRoad_Ahead:
	.string "Me has ganado más veces que yo\n"
	.string "a ti. Lo sé.\p"
	.string "¡Pero hoy no! ¡Con todo, {PLAYER}!$"

Poler_Text_VictoryRoad_Tie:
	.string "Vamos empatados. Quien gane\n"
	.string "hoy llega a la LIGA por delante.\p"
	.string "¡Con todo, {PLAYER}!$"

Poler_Text_VictoryRoad_Behind:
	.string "Te he ganado más veces que tú\n"
	.string "a mí. Pero no me fío.\p"
	.string "¡Con todo, {PLAYER}!$"

Poler_Text_VictoryRoad_Defeat:
	.string "Ja... ja. Eres increíble,\n"
	.string "{PLAYER}.$"

Poler_Text_VictoryRoad_Win:
	.string "¡POLER no se rinde nunca!$"

Poler_Text_VictoryRoad_AfterWon:
	.string "POLER: Ve. La LIGA te espera.\p"
	.string "Yo volveré a ALGARIA a entrenar.\n"
	.string "Cuando ganes la LIGA...\l"
	.string "búscame allí.$"

Poler_Text_VictoryRoad_AfterLost:
	.string "POLER: La LIGA te espera igual.\n"
	.string "Que yo te gane no te quita\l"
	.string "el sitio.\p"
	.string "Yo volveré a ALGARIA a entrenar.\n"
	.string "Cuando ganes la LIGA...\l"
	.string "búscame allí.$"

Poler_Text_Postgame_Intro:
	.string "POLER: ¡{PLAYER}! ¡Has ganado la LIGA!\p"
	.string "Te dije que me buscaras aquí.\n"
	.string "Y has venido.$"

Poler_Text_Postgame_PlayerSweep:
	.string "Nueve combates. Nueve derrotas.\n"
	.string "Ni una sola vez te he ganado.\p"
	.string "Pero cada derrota me ha hecho\n"
	.string "más fuerte. Este es el último...\l"
	.string "¡y es mío!$"

Poler_Text_Postgame_PlayerAhead:
	.string "Marcador: tú {STR_VAR_1}, yo {STR_VAR_2}.\n"
	.string "Me has ganado más veces, sí.\p"
	.string "Pero este es nuestro último\n"
	.string "combate. ¡Quiero ganarlo!$"

Poler_Text_Postgame_RivalAhead:
	.string "Marcador: tú {STR_VAR_1}, yo {STR_VAR_2}.\n"
	.string "Te he ganado más veces que tú\l"
	.string "a mí.\p"
	.string "Y aun así has llegado a\n"
	.string "CAMPEÓN... Eso no me lo esperaba.\p"
	.string "¡Demuéstrame que lo mereces!$"

Poler_Text_Postgame_RivalSweep:
	.string "Nueve combates y nunca me has\n"
	.string "ganado... y aun así eres CAMPEÓN.\p"
	.string "No lo entiendo. ¡Demuéstrame\n"
	.string "por qué!$"

Poler_Text_Postgame_Defeat:
	.string "Gracias, {PLAYER}. Ha sido el\n"
	.string "mejor combate de mi vida.$"

Poler_Text_Postgame_Win:
	.string "¡Gané al CAMPEÓN! ¡Gané!$"

Poler_Text_Final_PlayerMore:
	.string "POLER: Marcador final: tú {STR_VAR_1},\n"
	.string "yo {STR_VAR_2}.\p"
	.string "Me has ganado más veces. Eres\n"
	.string "mejor entrenador que yo, y lo\l"
	.string "acepto.\p"
	.string "Pero no pienso rendirme. Seguiré\n"
	.string "entrenando con METAGROSS.\p"
	.string "Por cierto: si vas a KANTO,\n"
	.string "busca a ADRIAN. Es el CAMPEÓN\l"
	.string "de allí... y mi mejor amigo.\p"
	.string "El día que te supere, serás el\n"
	.string "primero en saberlo. ¡Hasta\l"
	.string "entonces, {PLAYER}!$"

Poler_Text_Final_Tie:
	.string "POLER: Marcador final: tú {STR_VAR_1},\n"
	.string "yo {STR_VAR_2}. ¡Empate!\p"
	.string "Ja, ja... Después de tantos\n"
	.string "combates, ni tú ni yo.\p"
	.string "Supongo que eso nos convierte\n"
	.string "en rivales de verdad.\p"
	.string "Por cierto: si vas a KANTO,\n"
	.string "busca a ADRIAN. Es el CAMPEÓN\l"
	.string "de allí... y mi mejor amigo.\p"
	.string "¡El desempate lo jugaremos algún\n"
	.string "día! ¡Hasta entonces, {PLAYER}!$"

Poler_Text_Final_RivalMore:
	.string "POLER: Marcador final: tú {STR_VAR_1},\n"
	.string "yo {STR_VAR_2}.\p"
	.string "Te he ganado más veces que tú a\n"
	.string "mí... pero el CAMPEÓN eres tú.\p"
	.string "Y eso me dice que el título no\n"
	.string "lo es todo. Ni ganar tampoco.\p"
	.string "Iré a la LIGA y ganaré el título\n"
	.string "yo también. Entonces sabremos\l"
	.string "quién es el mejor.\p"
	.string "Por cierto: si vas a KANTO,\n"
	.string "busca a ADRIAN. Es el CAMPEÓN\l"
	.string "de allí... y mi mejor amigo.\p"
	.string "¡Hasta entonces, {PLAYER}!$"
