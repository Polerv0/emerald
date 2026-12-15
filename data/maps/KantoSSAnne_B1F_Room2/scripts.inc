@ KantoSSAnne_B1F_Room2: generado por tools/kanto/convert.py a partir de SSAnne_B1F_Room2_Frlg. No editar a mano.
KantoSSAnne_B1F_Room2_MapScripts::
	.byte 0

KantoSSAnne_B1F_Room2_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_HUEY, KantoSSAnne_B1F_Room2_Text_Obj0_Intro, KantoSSAnne_B1F_Room2_Text_Obj0_Defeat
	msgbox KantoSSAnne_B1F_Room2_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoSSAnne_B1F_Room2_EventScript_Obj1::
	finditem ITEM_TM_WATER_PULSE
	end



KantoSSAnne_B1F_Room2_Text_Obj0_Intro:
	.string "¡Los marineros también tenemos\n"
	.string "POKéMON!$"

KantoSSAnne_B1F_Room2_Text_Obj0_Defeat:
	.string "¡Eres bastante fuerte!$"

KantoSSAnne_B1F_Room2_Text_Obj0_After:
	.string "¡Pescamos a todos nuestros POKéMON en\n"
	.string "alta mar!$"

