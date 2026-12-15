@ KantoRocketHideout_B1F: generado por tools/kanto/convert.py a partir de RocketHideout_B1F_Frlg. No editar a mano.
KantoRocketHideout_B1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, KantoRocketHideout_B1F_OnTransition
	.byte 0

KantoRocketHideout_B1F_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_HIDEOUT_GRUNT_1, KantoRocketHideout_B1F_Text_Obj0_Intro, KantoRocketHideout_B1F_Text_Obj0_Defeat
	msgbox KantoRocketHideout_B1F_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoRocketHideout_B1F_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_HIDEOUT_GRUNT_2, KantoRocketHideout_B1F_Text_Obj1_Intro, KantoRocketHideout_B1F_Text_Obj1_Defeat
	msgbox KantoRocketHideout_B1F_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoRocketHideout_B1F_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_HIDEOUT_GRUNT_3, KantoRocketHideout_B1F_Text_Obj2_Intro, KantoRocketHideout_B1F_Text_Obj2_Defeat
	msgbox KantoRocketHideout_B1F_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoRocketHideout_B1F_EventScript_Obj3::
	trainerbattle_single TRAINER_KANTO_HIDEOUT_GRUNT_4, KantoRocketHideout_B1F_Text_Obj3_Intro, KantoRocketHideout_B1F_Text_Obj3_Defeat
	msgbox KantoRocketHideout_B1F_Text_Obj3_After, MSGBOX_AUTOCLOSE
	end

KantoRocketHideout_B1F_EventScript_Obj4::
	trainerbattle_single TRAINER_KANTO_HIDEOUT_GRUNT_5, KantoRocketHideout_B1F_Text_Obj4_Intro, KantoRocketHideout_B1F_Text_Obj4_Defeat
	msgbox KantoRocketHideout_B1F_Text_Obj4_After, MSGBOX_AUTOCLOSE
	end

KantoRocketHideout_B1F_EventScript_Obj5::
	finditem ITEM_MAX_REPEL
	end

KantoRocketHideout_B1F_EventScript_Obj6::
	finditem ITEM_HYPER_POTION
	end

KantoRocketHideout_B1F_OnTransition:
	setdynamicwarp MAP_KANTO_ROCKET_HIDEOUT_B1F, 24, 25
	end


KantoRocketHideout_B1F_Text_Obj0_Intro:
	.string "¡Has destrozado nuestros planes!$"

KantoRocketHideout_B1F_Text_Obj0_Defeat:
	.string "¡Chamuscado!$"

KantoRocketHideout_B1F_Text_Obj0_After:
	.string "¡No te vas a salir con la tuya,\n"
	.string "impresentable!$"

KantoRocketHideout_B1F_Text_Obj1_Intro:
	.string "¿Quién eres tú? ¿Y cómo has llegado\n"
	.string "aquí?$"

KantoRocketHideout_B1F_Text_Obj1_Defeat:
	.string "¡Auuu! ¡He perdido!$"

KantoRocketHideout_B1F_Text_Obj1_After:
	.string "¿Vas a luchar contra el TEAM ROCKET?$"

KantoRocketHideout_B1F_Text_Obj2_Intro:
	.string "¿Por qué has venido aquí?$"

KantoRocketHideout_B1F_Text_Obj2_Defeat:
	.string "¡Esto no funcionará!$"

KantoRocketHideout_B1F_Text_Obj2_After:
	.string "¡Vale, hablaré! ¡Toma el ascensor para\n"
	.string "ver a ATLAS!$"

KantoRocketHideout_B1F_Text_Obj3_Intro:
	.string "¡Alerta! ¡Nos invaden!$"

KantoRocketHideout_B1F_Text_Obj3_Defeat:
	.string "¡¡¡No lo he conseguido!!!$"

KantoRocketHideout_B1F_Text_Obj3_After:
	.string "Desde que GIOVANNI se fue, aquí manda\n"
	.string "ATLAS.$"

KantoRocketHideout_B1F_Text_Obj4_Intro:
	.string "¿Te has perdido? Pobre…$"

KantoRocketHideout_B1F_Text_Obj4_Defeat:
	.string "¿Por qué…?$"

KantoRocketHideout_B1F_Text_Obj4_After:
	.string "¡Con tanto lío se ha abierto la puerta!$"

