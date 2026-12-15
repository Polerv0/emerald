@ KantoSixIsland_GreenPath: generado por tools/kanto/convert.py a partir de SixIsland_GreenPath_Frlg. No editar a mano.
KantoSixIsland_GreenPath_MapScripts::
	.byte 0

KantoSixIsland_GreenPath_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_JACLYN, KantoSixIsland_GreenPath_Text_Obj0_Intro, KantoSixIsland_GreenPath_Text_Obj0_Defeat
	msgbox KantoSixIsland_GreenPath_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoSixIsland_GreenPath_EventScript_Sign0::
	msgbox KantoSixIsland_GreenPath_Text_Sign0, MSGBOX_SIGN
	end

KantoSixIsland_GreenPath_EventScript_Sign1::
	msgbox KantoSixIsland_GreenPath_Text_Sign1, MSGBOX_SIGN
	end



KantoSixIsland_GreenPath_Text_Obj0_Intro:
	.string "¿Mmm?...\p"
	.string "Me pareció haber elegido mi casa con\n"
	.string "TELETRANSPORTE, pero... ¿dónde estoy?$"

KantoSixIsland_GreenPath_Text_Obj0_Defeat:
	.string "¡Auuuuuch!$"

KantoSixIsland_GreenPath_Text_Obj0_After:
	.string "No sé muy bien dónde estoy...\p"
	.string "Debo centrarme en TELETRANSPORTE para\n"
	.string "volver a mi casa...$"

KantoSixIsland_GreenPath_Text_Sign0:
	.string "VÍA VERDE\p"
	.string "¡Hay que tener respeto hasta por el\n"
	.string "último seto!$"

KantoSixIsland_GreenPath_Text_Sign1:
	.string "VÍA VERDE\p"
	.string "HACIA EL BOSQUEJO$"

