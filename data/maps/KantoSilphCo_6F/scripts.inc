@ KantoSilphCo_6F: generado por tools/kanto/convert.py a partir de SilphCo_6F_Frlg. No editar a mano.
KantoSilphCo_6F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, KantoSilphCo_6F_OnTransition
	.byte 0

KantoSilphCo_6F_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_SILPH_GRUNT_8, KantoSilphCo_6F_Text_Obj0_Intro, KantoSilphCo_6F_Text_Obj0_Defeat
	msgbox KantoSilphCo_6F_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoSilphCo_6F_EventScript_Obj1::
	msgbox KantoSilphCo_6F_Text_Obj1, MSGBOX_NPC
	end

KantoSilphCo_6F_EventScript_Obj2::
	msgbox KantoSilphCo_6F_Text_Obj2, MSGBOX_NPC
	end

KantoSilphCo_6F_EventScript_Obj3::
	msgbox KantoSilphCo_6F_Text_Obj3, MSGBOX_NPC
	end

KantoSilphCo_6F_EventScript_Obj4::
	msgbox KantoSilphCo_6F_Text_Obj4, MSGBOX_NPC
	end

KantoSilphCo_6F_EventScript_Obj5::
	msgbox KantoSilphCo_6F_Text_Obj5, MSGBOX_NPC
	end

KantoSilphCo_6F_EventScript_Obj6::
	trainerbattle_single TRAINER_KANTO_TAYLOR, KantoSilphCo_6F_Text_Obj6_Intro, KantoSilphCo_6F_Text_Obj6_Defeat
	msgbox KantoSilphCo_6F_Text_Obj6_After, MSGBOX_AUTOCLOSE
	end

KantoSilphCo_6F_EventScript_Obj7::
	finditem ITEM_HP_UP
	end

KantoSilphCo_6F_EventScript_Obj8::
	finditem ITEM_ULTRA_BALL
	end

KantoSilphCo_6F_EventScript_Obj9::
	trainerbattle_single TRAINER_KANTO_SILPH_GRUNT_9, KantoSilphCo_6F_Text_Obj9_Intro, KantoSilphCo_6F_Text_Obj9_Defeat
	msgbox KantoSilphCo_6F_Text_Obj9_After, MSGBOX_AUTOCLOSE
	end

KantoSilphCo_6F_EventScript_Sign5::
	msgbox KantoSilphCo_6F_Text_Sign5, MSGBOX_SIGN
	end

KantoSilphCo_6F_OnTransition:
	setdynamicwarp MAP_KANTO_SILPH_CO_6F, 20, 3
	end


KantoSilphCo_6F_Text_Obj0_Intro:
	.string "¡Soy uno de los 4 HERMANOS ROCKET!$"

KantoSilphCo_6F_Text_Obj0_Defeat:
	.string "¡Qué paliza!$"

KantoSilphCo_6F_Text_Obj0_After:
	.string "¡No importa! ¡Mis hermanos me vengarán!$"

KantoSilphCo_6F_Text_Obj1:
	.string "¡Oh, por favor! ¡Ayúdame!$"

KantoSilphCo_6F_Text_Obj2:
	.string "¡Míralo! ¡Es tan cobarde!$"

KantoSilphCo_6F_Text_Obj3:
	.string "Deben de haber elegido SILPH por\n"
	.string "nuestros productos POKéMON.$"

KantoSilphCo_6F_Text_Obj4:
	.string "¡Los ROCKET vinieron y se apoderaron de\n"
	.string "todo el edificio!$"

KantoSilphCo_6F_Text_Obj5:
	.string "¡El TEAM ROCKET quiere conquistar el\n"
	.string "mundo con sus POKéMON!$"

KantoSilphCo_6F_Text_Obj6_Intro:
	.string "No puedo con el PRESIDENTE…\p"
	.string "¡No debía haberme enviado a la\n"
	.string "SUCURSAL TIKSI!$"

KantoSilphCo_6F_Text_Obj6_Defeat:
	.string "¡Estoy acabado!$"

KantoSilphCo_6F_Text_Obj6_After:
	.string "¿La SUCURSAL TIKSI? ¡Está en medio de\n"
	.string "la nada!$"

KantoSilphCo_6F_Text_Obj9_Intro:
	.string "¿Te atreves a traicionar al TEAM\n"
	.string "ROCKET?$"

KantoSilphCo_6F_Text_Obj9_Defeat:
	.string "¡Debería darte vergüenza!$"

KantoSilphCo_6F_Text_Obj9_After:
	.string "¡Si apoyas la justicia, traicionarás al\n"
	.string "malvado!$"

KantoSilphCo_6F_Text_Sign5:
	.string "OFICINA CENTRAL DE SILPH S.A.\p"
	.string "P5$"

