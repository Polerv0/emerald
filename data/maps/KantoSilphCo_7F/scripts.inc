@ KantoSilphCo_7F: generado por tools/kanto/convert.py a partir de SilphCo_7F_Frlg. No editar a mano.
KantoSilphCo_7F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, KantoSilphCo_7F_OnTransition
	.byte 0

KantoSilphCo_7F_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_SILPH_GRUNT_10, KantoSilphCo_7F_Text_Obj2_Intro, KantoSilphCo_7F_Text_Obj2_Defeat
	msgbox KantoSilphCo_7F_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoSilphCo_7F_EventScript_Obj3::
	trainerbattle_single TRAINER_KANTO_SILPH_GRUNT_11, KantoSilphCo_7F_Text_Obj3_Intro, KantoSilphCo_7F_Text_Obj3_Defeat
	msgbox KantoSilphCo_7F_Text_Obj3_After, MSGBOX_AUTOCLOSE
	end

KantoSilphCo_7F_EventScript_Obj4::
	trainerbattle_single TRAINER_KANTO_SILPH_GRUNT_19, KantoSilphCo_7F_Text_Obj4_Intro, KantoSilphCo_7F_Text_Obj4_Defeat
	msgbox KantoSilphCo_7F_Text_Obj4_After, MSGBOX_AUTOCLOSE
	end

KantoSilphCo_7F_EventScript_Obj5::
	msgbox KantoSilphCo_7F_Text_Obj5, MSGBOX_NPC
	end

KantoSilphCo_7F_EventScript_Obj6::
	msgbox KantoSilphCo_7F_Text_Obj6, MSGBOX_NPC
	end

KantoSilphCo_7F_EventScript_Obj7::
	msgbox KantoSilphCo_7F_Text_Obj7, MSGBOX_NPC
	end

KantoSilphCo_7F_EventScript_Obj8::
	trainerbattle_single TRAINER_KANTO_JOSHUA, KantoSilphCo_7F_Text_Obj8_Intro, KantoSilphCo_7F_Text_Obj8_Defeat
	msgbox KantoSilphCo_7F_Text_Obj8_After, MSGBOX_AUTOCLOSE
	end

KantoSilphCo_7F_EventScript_Obj9::
	finditem ITEM_CALCIUM
	end

KantoSilphCo_7F_EventScript_Obj10::
	finditem ITEM_TM_HYPER_BEAM
	end

KantoSilphCo_7F_EventScript_Sign13::
	msgbox KantoSilphCo_7F_Text_Sign13, MSGBOX_SIGN
	end

KantoSilphCo_7F_EventScript_LaprasGuy::
	lock
	faceplayer
	goto_if_set FLAG_KANTO_RECEIVED_LAPRAS, KantoSilphCo_7F_EventScript_LaprasGuyDone
	msgbox KantoSilphCo_7F_Text_LaprasGift, MSGBOX_DEFAULT
	givemon SPECIES_LAPRAS, 60
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, KantoSilphCo_7F_EventScript_LaprasGuyFull
	playfanfare MUS_OBTAIN_ITEM
	message KantoSilphCo_7F_Text_ReceivedLapras
	waitmessage
	waitfanfare
	setflag FLAG_KANTO_RECEIVED_LAPRAS
	msgbox KantoSilphCo_7F_Text_LaprasInfo, MSGBOX_DEFAULT
	release
	end

KantoSilphCo_7F_EventScript_LaprasGuyFull::
	msgbox KantoSilphCo_7F_Text_LaprasFull, MSGBOX_DEFAULT
	release
	end

KantoSilphCo_7F_EventScript_LaprasGuyDone::
	msgbox KantoSilphCo_7F_Text_LaprasInfo, MSGBOX_DEFAULT
	release
	end
KantoSilphCo_7F_OnTransition:
	setdynamicwarp MAP_KANTO_SILPH_CO_7F, 23, 3
	end


KantoSilphCo_7F_Text_Obj2_Intro:
	.string "¡Soy uno de los 4 HERMANOS ROCKET!$"

KantoSilphCo_7F_Text_Obj2_Defeat:
	.string "¡Auch! ¡Hermanos, he perdido!$"

KantoSilphCo_7F_Text_Obj2_After:
	.string "No importa. ¡Mis hermanos te devolverán\n"
	.string "el favor!$"

KantoSilphCo_7F_Text_Obj3_Intro:
	.string "¿Que nos invaden? ¿No serás tú?$"

KantoSilphCo_7F_Text_Obj3_Defeat:
	.string "¡Vale! ¡He perdido!$"

KantoSilphCo_7F_Text_Obj3_After:
	.string "¡Vete a casa antes de que se enfade\n"
	.string "ATENEA!$"

KantoSilphCo_7F_Text_Obj4_Intro:
	.string "¡Oh, oh! ¿Qué tenemos por aquí?$"

KantoSilphCo_7F_Text_Obj4_Defeat:
	.string "¡Luces fuera!$"

KantoSilphCo_7F_Text_Obj4_After:
	.string "¡No encontrarás a ATENEA con sólo\n"
	.string "merodear por ahí!$"

KantoSilphCo_7F_Text_Obj5:
	.string "¡Oye! ¡Este lugar es muy peligroso!\p"
	.string "¿Has venido a salvarme? ¡Pues no\n"
	.string "puedes!$"

KantoSilphCo_7F_Text_Obj6:
	.string "¡El TEAM ROCKET busca la MASTER BALL\n"
	.string "para poder atrapar cualquier tipo de\l"
	.string "POKéMON!$"

KantoSilphCo_7F_Text_Obj7:
	.string "¡Sería horrible que el TEAM ROCKET se\n"
	.string "hiciera con SILPH S.A. o con nuestros\l"
	.string "POKéMON!$"

KantoSilphCo_7F_Text_Obj8_Intro:
	.string "¡Ejem!\p"
	.string "¿Me confundiste con un empleado de\n"
	.string "SILPH?$"

KantoSilphCo_7F_Text_Obj8_Defeat:
	.string "¡Estoy acabado!$"

KantoSilphCo_7F_Text_Obj8_After:
	.string "¡A pesar de tu edad, eres genial\n"
	.string "entrenando POKéMON!$"

KantoSilphCo_7F_Text_Sign13:
	.string "OFICINA CENTRAL DE SILPH S.A.\p"
	.string "P6$"

KantoSilphCo_7F_Text_LaprasGift:
	.string "¡Hola! ¡Tú no eres de los ROCKET! ¿Has\n"
	.string "venido a salvarnos? ¡Pues gracias!\p"
	.string "Voy a darte este POKéMON. Aquí lo\n"
	.string "tenían encerrado.$"

KantoSilphCo_7F_Text_ReceivedLapras:
	.string "¡{PLAYER} ha recibido un LAPRAS!$"

KantoSilphCo_7F_Text_LaprasInfo:
	.string "Es un LAPRAS. Es muy inteligente y le\n"
	.string "encanta llevar gente sobre su lomo.\p"
	.string "Seguro que contigo será feliz.$"

KantoSilphCo_7F_Text_LaprasFull:
	.string "Vaya, no tienes sitio para él.\p"
	.string "Libera un hueco en el PC y vuelve.$"

