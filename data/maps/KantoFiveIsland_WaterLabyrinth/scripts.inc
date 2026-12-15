@ KantoFiveIsland_WaterLabyrinth: generado por tools/kanto/convert.py a partir de FiveIsland_WaterLabyrinth_Frlg. No editar a mano.
KantoFiveIsland_WaterLabyrinth_MapScripts::
	.byte 0

KantoFiveIsland_WaterLabyrinth_EventScript_Obj0::
	msgbox KantoFiveIsland_WaterLabyrinth_Text_Obj0, MSGBOX_NPC
	end

KantoFiveIsland_WaterLabyrinth_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_ALIZE, KantoFiveIsland_WaterLabyrinth_Text_Obj1_Intro, KantoFiveIsland_WaterLabyrinth_Text_Obj1_Defeat
	msgbox KantoFiveIsland_WaterLabyrinth_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end



KantoFiveIsland_WaterLabyrinth_Text_Obj0:
	.string "Vas de aquí para allá, ¿no?\p"
	.string "¿Y no es mucha paliza para tus POKéMON?\p"
	.string "Voy a echarles un vistazo. ... ... ... ... ... ...\p"
	.string "Mmm... Ya veo... ¡Están en plena forma!$"

KantoFiveIsland_WaterLabyrinth_Text_Obj1_Intro:
	.string "Éste es un sitio estupendo para criar\n"
	.string "POKéMON.$"

KantoFiveIsland_WaterLabyrinth_Text_Obj1_Defeat:
	.string "¡Tus POKéMON van de maravilla!$"

KantoFiveIsland_WaterLabyrinth_Text_Obj1_After:
	.string "Creo que eres genial criando POKéMON.$"

