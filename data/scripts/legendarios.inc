@ Generado por tools/legendarios/generar.py. No editar a mano.

Leg_EventScript_Lugia::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_LUGIA, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	seteventmon SPECIES_LUGIA, 70
	setvar VAR_0x8007, 0
	goto Leg_EventScript_Combate
	end

Leg_EventScript_HoOh::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_HO_OH, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	seteventmon SPECIES_HO_OH, 70
	setvar VAR_0x8007, 1
	goto Leg_EventScript_Combate
	end

Leg_EventScript_Giratina::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_GIRATINA, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	seteventmon SPECIES_GIRATINA, 70
	setvar VAR_0x8007, 2
	goto Leg_EventScript_Combate
	end

Leg_EventScript_Yveltal::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_YVELTAL, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	seteventmon SPECIES_YVELTAL, 70
	setvar VAR_0x8007, 3
	goto Leg_EventScript_Combate
	end

Leg_EventScript_Reshiram::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_RESHIRAM, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	seteventmon SPECIES_RESHIRAM, 70
	setvar VAR_0x8007, 4
	goto Leg_EventScript_Combate
	end

Leg_EventScript_Zekrom::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_ZEKROM, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	seteventmon SPECIES_ZEKROM, 70
	setvar VAR_0x8007, 5
	goto Leg_EventScript_Combate
	end

Leg_EventScript_Kyurem::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_KYUREM, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	seteventmon SPECIES_KYUREM, 70
	setvar VAR_0x8007, 6
	goto Leg_EventScript_Combate
	end

Leg_EventScript_Necrozma::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_NECROZMA, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	seteventmon SPECIES_NECROZMA, 70
	setvar VAR_0x8007, 7
	goto Leg_EventScript_Combate
	end

Leg_EventScript_Zacian::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_ZACIAN, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	seteventmon SPECIES_ZACIAN, 70
	setvar VAR_0x8007, 8
	goto Leg_EventScript_Combate
	end

Leg_EventScript_Koraidon::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_KORAIDON, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	seteventmon SPECIES_KORAIDON, 70
	setvar VAR_0x8007, 9
	goto Leg_EventScript_Combate
	end

Leg_EventScript_Moltres::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_MOLTRES, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	seteventmon SPECIES_MOLTRES, 70
	setvar VAR_0x8007, 10
	goto Leg_EventScript_Combate
	end

Leg_EventScript_Zapdos::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_ZAPDOS, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	seteventmon SPECIES_ZAPDOS, 70
	setvar VAR_0x8007, 11
	goto Leg_EventScript_Combate
	end

Leg_EventScript_Combate::
	special Legendarios_AntesDelCombate
	special BattleSetup_StartLegendaryBattle
	specialvar VAR_RESULT, GetBattleOutcome
	special Legendarios_DespuesDelCombate
	goto_if_eq VAR_RESULT, B_OUTCOME_RAN, Leg_EventScript_Huiste
	goto_if_eq VAR_RESULT, B_OUTCOME_PLAYER_TELEPORTED, Leg_EventScript_Huiste
	fadescreenswapbuffers FADE_TO_BLACK
	removeobject VAR_LAST_TALKED
	fadescreenswapbuffers FADE_FROM_BLACK
	release
	end

@ Has huido: se queda en su sitio
Leg_EventScript_Huiste::
	release
	end
