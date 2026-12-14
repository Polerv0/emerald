@ ============================================================
@ Desbloqueo escalonado de mecánicas especiales
@   Pulsera Z   -> CANDELA (gimnasio de Lavacalda)
@   Mega-Aro    -> MÁXIMO (Ruta 120, junto al Detector Devon)
@   Orbe Tera   -> GALÁN (gimnasio de Arrecípolis)
@   Maximuñequera -> POLER (combate postgame en Ciudad Algaria)
@ ============================================================

Gimmick_EventScript_FlanneryGiveZRing::
	msgbox Gimmick_Text_FlanneryZRing, MSGBOX_DEFAULT
	giveitem ITEM_Z_POWER_RING
	giveitem ITEM_FIRIUM_Z
	msgbox Gimmick_Text_FlanneryZRingExplain, MSGBOX_DEFAULT
	return

Gimmick_EventScript_StevenGiveMegaRing::
	msgbox Gimmick_Text_StevenMegaRing, MSGBOX_DEFAULT
	giveitem ITEM_MEGA_RING
	msgbox Gimmick_Text_StevenMegaRingExplain, MSGBOX_DEFAULT
	msgbox Gimmick_Text_StevenStarterStone, MSGBOX_DEFAULT
	switch VAR_STARTER_MON
	case 0, Gimmick_EventScript_GiveSceptilite
	case 1, Gimmick_EventScript_GiveBlazikenite
	case 2, Gimmick_EventScript_GiveSwampertite
	return

Gimmick_EventScript_GiveSceptilite::
	giveitem ITEM_SCEPTILITE
	return

Gimmick_EventScript_GiveBlazikenite::
	giveitem ITEM_BLAZIKENITE
	return

Gimmick_EventScript_GiveSwampertite::
	giveitem ITEM_SWAMPERTITE
	return

Gimmick_EventScript_JuanGiveTeraOrb::
	msgbox Gimmick_Text_JuanTeraOrb, MSGBOX_DEFAULT
	giveitem ITEM_TERA_ORB
	setflag B_FLAG_TERA_ORB_CHARGED
	msgbox Gimmick_Text_JuanTeraOrbExplain, MSGBOX_DEFAULT
	return

Gimmick_EventScript_PolerGiveDynamaxBand::
	msgbox Gimmick_Text_PolerDynamaxBand, MSGBOX_DEFAULT
	giveitem ITEM_DYNAMAX_BAND
	msgbox Gimmick_Text_PolerDynamaxBandExplain, MSGBOX_DEFAULT
	return

Gimmick_Text_FlanneryZRing:
	.string "¡Ah, espera! Una cosa más.\p"
	.string "Esto lo encontré en lo más hondo\n"
	.string "del volcán. Creo que tú sabrás\l"
	.string "sacarle partido.$"

Gimmick_Text_FlanneryZRingExplain:
	.string "Es una PULSERA Z. Si tu POKéMON\n"
	.string "lleva un cristal Z, puede desatar\l"
	.string "un movimiento Z una vez por combate.\p"
	.string "Te he dado también el cristal de\n"
	.string "tipo FUEGO. ¡Mi favorito!\p"
	.string "Hay más cristales escondidos por\n"
	.string "todo HOENN. ¡A por ellos!$"

Gimmick_Text_StevenMegaRing:
	.string "MÁXIMO: Y quiero que tengas esto\n"
	.string "también.$"

Gimmick_Text_StevenMegaRingExplain:
	.string "MÁXIMO: Es un MEGA-ARO.\p"
	.string "Si un POKéMON lleva su MEGAPIEDRA\n"
	.string "y tú llevas el MEGA-ARO, podrá\l"
	.string "megaevolucionar en combate.\p"
	.string "Las MEGAPIEDRAS están escondidas\n"
	.string "por todo HOENN. Seguro que las\l"
	.string "encuentras.$"

Gimmick_Text_StevenStarterStone:
	.string "MÁXIMO: Y esta MEGAPIEDRA es para\n"
	.string "el primer POKéMON que te acompañó.\p"
	.string "Cuando evolucione del todo, podrá\n"
	.string "megaevolucionar.$"

Gimmick_Text_JuanTeraOrb:
	.string "Antes de que te vayas, acepta este\n"
	.string "regalo. Es digno de tu elegancia.$"

Gimmick_Text_JuanTeraOrbExplain:
	.string "El ORBE TERACRISTAL hace brillar a\n"
	.string "tu POKéMON como una gema y cambia\l"
	.string "su tipo al de su teratipo.\p"
	.string "Se gasta al usarlo, pero se recarga\n"
	.string "en cualquier CENTRO POKéMON.$"

Gimmick_Text_PolerDynamaxBand:
	.string "POLER: Toma. Me la regaló un\n"
	.string "entrenador de una región lejana.\p"
	.string "Creo que tú le sacarás más partido.$"

Gimmick_Text_PolerDynamaxBandExplain:
	.string "POLER: Es una MAXIMUÑEQUERA.\n"
	.string "Hace gigante a tu POKéMON durante\l"
	.string "tres turnos.\p"
	.string "Solo funciona en los combates\n"
	.string "importantes: líderes de gimnasio,\l"
	.string "la LIGA... y contra mí.$"
