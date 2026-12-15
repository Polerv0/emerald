@ KantoFiveIsland_MemorialPillar: generado por tools/kanto/convert.py a partir de FiveIsland_MemorialPillar_Frlg. No editar a mano.
KantoFiveIsland_MemorialPillar_MapScripts::
	.byte 0

KantoFiveIsland_MemorialPillar_EventScript_Obj0::
	msgbox KantoFiveIsland_MemorialPillar_Text_Obj0, MSGBOX_NPC
	end

KantoFiveIsland_MemorialPillar_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_MILO, KantoFiveIsland_MemorialPillar_Text_Obj1_Intro, KantoFiveIsland_MemorialPillar_Text_Obj1_Defeat
	msgbox KantoFiveIsland_MemorialPillar_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoFiveIsland_MemorialPillar_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_CHAZ, KantoFiveIsland_MemorialPillar_Text_Obj2_Intro, KantoFiveIsland_MemorialPillar_Text_Obj2_Defeat
	msgbox KantoFiveIsland_MemorialPillar_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoFiveIsland_MemorialPillar_EventScript_Obj3::
	trainerbattle_single TRAINER_KANTO_HAROLD, KantoFiveIsland_MemorialPillar_Text_Obj3_Intro, KantoFiveIsland_MemorialPillar_Text_Obj3_Defeat
	msgbox KantoFiveIsland_MemorialPillar_Text_Obj3_After, MSGBOX_AUTOCLOSE
	end

KantoFiveIsland_MemorialPillar_EventScript_Obj4::
	finditem ITEM_METAL_COAT
	end

KantoFiveIsland_MemorialPillar_EventScript_Sign0::
	msgbox KantoFiveIsland_MemorialPillar_Text_Sign0, MSGBOX_SIGN
	end



KantoFiveIsland_MemorialPillar_Text_Obj0:
	.string "Mmm, así me gusta, que esté reluciente...\p"
	.string "Aquí descansa mi ONIX... Se llamaba\n"
	.string "TECTONIX...$"

KantoFiveIsland_MemorialPillar_Text_Obj1_Intro:
	.string "Soy el mayor de los HERMANOS PÁJARO.\p"
	.string "Lo mejor que tienen los pájaros debe de\n"
	.string "ser el pico.$"

KantoFiveIsland_MemorialPillar_Text_Obj1_Defeat:
	.string "¡Eso sí que ha sido como un picotazo!$"

KantoFiveIsland_MemorialPillar_Text_Obj1_After:
	.string "Desde aquí se puede ir volando a ISLA\n"
	.string "QUARTA.$"

KantoFiveIsland_MemorialPillar_Text_Obj2_Intro:
	.string "Soy el mediano de los HERMANOS PÁJARO.\p"
	.string "Lo mejor que tienen los pájaros deben\n"
	.string "de ser las alas.$"

KantoFiveIsland_MemorialPillar_Text_Obj2_Defeat:
	.string "¡Qué batida!$"

KantoFiveIsland_MemorialPillar_Text_Obj2_After:
	.string "Más adelante hay un tipo de lo más\n"
	.string "extraño.$"

KantoFiveIsland_MemorialPillar_Text_Obj3_Intro:
	.string "Soy el pequeño de los HERMANOS PÁJARO.\p"
	.string "Lo mejor que tienen los pájaros deben\n"
	.string "de ser las plumas.$"

KantoFiveIsland_MemorialPillar_Text_Obj3_Defeat:
	.string "Con tanta pluma me he despistado...$"

KantoFiveIsland_MemorialPillar_Text_Obj3_After:
	.string "A mí me encanta ver pájaros POKéMON\n"
	.string "jugueteando tan contentos.$"

KantoFiveIsland_MemorialPillar_Text_Sign0:
	.string "“Aquí yace TECTONIX”, pone en una\n"
	.string "piedra.\p"
	.string "Enfrente, hay una LIMONADA a modo de\n"
	.string "ofrenda.$"

