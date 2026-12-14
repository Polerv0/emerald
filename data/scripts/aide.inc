Aide_EventScript_HaventCaughtEnough::
	msgbox Aide_Text_HaventCaughtEnoughMonsForItem
	release
	end

Aide_EventScript_NoRoomForItem::
	msgbox Aide_Text_DontHaveAnyRoomForItem
	release
	end

Aide_EventScript_DeclineCheckMons::
	msgbox Aide_Text_GetEnoughMonsComeBackForItem
	release
	end

Aide_Text_HaventCaughtEnoughMonsForItem::
	.string "Veamos...\n"
	.string "¡Oh! ¡Atrapaste solamente {STR_VAR_3} tipos\l"
	.string "de POKéMON!\p"
	.string "Necesitas {STR_VAR_1} tipos si quieres\n"
	.string "{STR_VAR_2}.$"

Aide_Text_GetEnoughMonsComeBackForItem::
	.string "¡Ah! Ya veo.\p"
	.string "Cuando tengas {STR_VAR_1} tipos, vuelve\n"
	.string "a por {STR_VAR_2}.$"

Aide_Text_DontHaveAnyRoomForItem::
	.string "¡Oh! Ya veo que no tienes sitio\n"
	.string "para {STR_VAR_2}.$"
