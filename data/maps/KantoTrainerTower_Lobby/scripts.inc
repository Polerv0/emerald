@ KantoTrainerTower_Lobby: generado por tools/kanto/convert.py a partir de TrainerTower_Lobby_Frlg. No editar a mano.
KantoTrainerTower_Lobby_MapScripts::
	.byte 0

KantoTrainerTower_Lobby_EventScript_Obj0::
	setvar VAR_0x800B, LOCALID_KANTO_TRAINER_TOWER_LOBBY_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

KantoTrainerTower_Lobby_EventScript_Obj1::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart KantoTrainerTower_Lobby_Pokemart1
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

KantoTrainerTower_Lobby_EventScript_Obj2::
	msgbox KantoTrainerTower_Lobby_Text_Obj2, MSGBOX_NPC
	end

KantoTrainerTower_Lobby_EventScript_Obj3::
	msgbox KantoTrainerTower_Lobby_Text_Obj3, MSGBOX_NPC
	end

KantoTrainerTower_Lobby_EventScript_Obj4::
	msgbox KantoTrainerTower_Lobby_Text_Obj4, MSGBOX_NPC
	end

KantoTrainerTower_Lobby_EventScript_Sign0::
	msgbox KantoTrainerTower_Lobby_Text_Sign0, MSGBOX_SIGN
	end


	.align 2
KantoTrainerTower_Lobby_Pokemart1:
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_FULL_RESTORE
	.2byte ITEM_MAX_POTION
	.2byte ITEM_MAX_REVIVE
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_MAX_ELIXIR
	.2byte ITEM_X_ATTACK
	.2byte ITEM_X_DEFENSE
	.2byte ITEM_X_SPEED
	.2byte ITEM_X_SP_ATK
	pokemartlistend

KantoTrainerTower_Lobby_Text_Obj2:
	.string "¡Hola!\p"
	.string "¡Ésta es la TORRE DESAFÍO, punto de\n"
	.string "encuentro de ENTRENADORES de todos\l"
	.string "sitios!\p"
	.string "Sube los ocho pisos derrotando a los\n"
	.string "ENTRENADORES y llega hasta el DUEÑO en\l"
	.string "la azotea.\p"
	.string "¡Ah, piensa que aquí no se ganan puntos\n"
	.string "de EXP.! El ascensor está averiado: toca\l"
	.string "ir por las escaleras.$"

KantoTrainerTower_Lobby_Text_Obj3:
	.string "Yo he venido para ver lo fuerte que soy.\p"
	.string "¿Cómo serán los ENTRENADORES con los\n"
	.string "que me tendré que enfrentar?\p"
	.string "¡Qué nervios!$"

KantoTrainerTower_Lobby_Text_Obj4:
	.string "Uffffff... Estoy agotado...\p"
	.string "¡No por los combates, no! ¡Es por las\n"
	.string "escaleras!...\p"
	.string "¡Son peores que las peleas!$"

KantoTrainerTower_Lobby_Text_Sign0:
	.string "TORRE DESAFÍO\p"
	.string "Ocho pisos de ENTRENADORES. El DUEÑO\n"
	.string "espera en la azotea.$"

