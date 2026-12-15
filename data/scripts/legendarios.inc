@ Generado por tools/legendarios/generar.py. No editar a mano.

@ INVESTIGADOR de CIUDAD COLOSALIA: pista del primer legendario sin capturar
Leg_EventScript_Investigador::
	lock
	faceplayer
	goto_if_unset FLAG_SYS_GAME_CLEAR, Leg_EventScript_AntesDeLaLiga
	special Legendarios_BuscarPista
	goto_if_eq VAR_RESULT, 0xFFFF, Leg_EventScript_Todos
	msgbox Leg_Text_Saludo, MSGBOX_DEFAULT
	call_if_eq VAR_RESULT, 0, Leg_EventScript_PistaLugia
	call_if_eq VAR_RESULT, 1, Leg_EventScript_PistaHoOh
	call_if_eq VAR_RESULT, 2, Leg_EventScript_PistaGiratina
	call_if_eq VAR_RESULT, 3, Leg_EventScript_PistaYveltal
	call_if_eq VAR_RESULT, 4, Leg_EventScript_PistaReshiram
	call_if_eq VAR_RESULT, 5, Leg_EventScript_PistaZekrom
	call_if_eq VAR_RESULT, 6, Leg_EventScript_PistaKyurem
	call_if_eq VAR_RESULT, 7, Leg_EventScript_PistaNecrozma
	call_if_eq VAR_RESULT, 8, Leg_EventScript_PistaZacian
	call_if_eq VAR_RESULT, 9, Leg_EventScript_PistaKoraidon
	call_if_eq VAR_RESULT, 10, Leg_EventScript_PistaMoltres
	call_if_eq VAR_RESULT, 11, Leg_EventScript_PistaZapdos
	call_if_eq VAR_RESULT, 12, Leg_EventScript_PistaArticuno
	call_if_eq VAR_RESULT, 13, Leg_EventScript_PistaMewtwo
	call_if_eq VAR_RESULT, 14, Leg_EventScript_PistaHeatran
	call_if_eq VAR_RESULT, 15, Leg_EventScript_PistaPalkia
	call_if_eq VAR_0x8005, TRUE, Leg_EventScript_Vuelve
	release
	end

Leg_EventScript_AntesDeLaLiga::
	msgbox Leg_Text_AntesDeLaLiga, MSGBOX_DEFAULT
	release
	end

Leg_EventScript_Todos::
	msgbox Leg_Text_Todos, MSGBOX_DEFAULT
	release
	end

Leg_EventScript_Vuelve::
	msgbox Leg_Text_Vuelve, MSGBOX_DEFAULT
	return

Leg_EventScript_PistaLugia::
	msgbox Leg_Text_PistaLugia, MSGBOX_DEFAULT
	return

Leg_EventScript_PistaHoOh::
	msgbox Leg_Text_PistaHoOh, MSGBOX_DEFAULT
	return

Leg_EventScript_PistaGiratina::
	msgbox Leg_Text_PistaGiratina, MSGBOX_DEFAULT
	return

Leg_EventScript_PistaYveltal::
	msgbox Leg_Text_PistaYveltal, MSGBOX_DEFAULT
	return

Leg_EventScript_PistaReshiram::
	msgbox Leg_Text_PistaReshiram, MSGBOX_DEFAULT
	return

Leg_EventScript_PistaZekrom::
	msgbox Leg_Text_PistaZekrom, MSGBOX_DEFAULT
	return

Leg_EventScript_PistaKyurem::
	msgbox Leg_Text_PistaKyurem, MSGBOX_DEFAULT
	return

Leg_EventScript_PistaNecrozma::
	msgbox Leg_Text_PistaNecrozma, MSGBOX_DEFAULT
	return

Leg_EventScript_PistaZacian::
	msgbox Leg_Text_PistaZacian, MSGBOX_DEFAULT
	return

Leg_EventScript_PistaKoraidon::
	msgbox Leg_Text_PistaKoraidon, MSGBOX_DEFAULT
	return

Leg_EventScript_PistaMoltres::
	msgbox Leg_Text_PistaMoltres, MSGBOX_DEFAULT
	return

Leg_EventScript_PistaZapdos::
	msgbox Leg_Text_PistaZapdos, MSGBOX_DEFAULT
	return

Leg_EventScript_PistaArticuno::
	msgbox Leg_Text_PistaArticuno, MSGBOX_DEFAULT
	return

Leg_EventScript_PistaMewtwo::
	msgbox Leg_Text_PistaMewtwo, MSGBOX_DEFAULT
	return

Leg_EventScript_PistaHeatran::
	msgbox Leg_Text_PistaHeatran, MSGBOX_DEFAULT
	return

Leg_EventScript_PistaPalkia::
	msgbox Leg_Text_PistaPalkia, MSGBOX_DEFAULT
	return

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

Leg_EventScript_Articuno::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_ARTICUNO, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	seteventmon SPECIES_ARTICUNO, 70
	setvar VAR_0x8007, 12
	goto Leg_EventScript_Combate
	end

Leg_EventScript_Mewtwo::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_MEWTWO, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	seteventmon SPECIES_MEWTWO, 70
	setvar VAR_0x8007, 13
	goto Leg_EventScript_Combate
	end

Leg_EventScript_Heatran::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_HEATRAN, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	seteventmon SPECIES_HEATRAN, 70
	setvar VAR_0x8007, 14
	goto Leg_EventScript_Combate
	end

Leg_EventScript_Palkia::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_PALKIA, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	seteventmon SPECIES_PALKIA, 70
	setvar VAR_0x8007, 15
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

Leg_Text_AntesDeLaLiga:
	.string "Estudio a los POKéMON legendarios de\n"
	.string "otras regiones.\p"
	.string "Dicen que algunos llegarán a HOENN y a\n"
	.string "KANTO cuando haya un nuevo CAMPEÓN.\l"
	.string "Vuelve a verme cuando lo seas.$"

Leg_Text_Saludo:
	.string "¡Hola, CAMPEÓN! Desde que entraste en\n"
	.string "el SALÓN DE LA FAMA han aparecido\l"
	.string "POKéMON legendarios de otras regiones.\p"
	.string "Aún te quedan {STR_VAR_1} por capturar. Te cuento\n"
	.string "lo que sé del siguiente.$"

Leg_Text_Vuelve:
	.string "Ese lo debilitaste, así que ahora mismo\n"
	.string "no está. Volverá cuando ganes la LIGA\l"
	.string "otra vez.$"

Leg_Text_Todos:
	.string "¡Increíble! Has capturado a todos los\n"
	.string "legendarios. Ya no me queda nada que\l"
	.string "enseñarte.\p"
	.string "Gracias por ayudarme con mi\n"
	.string "investigación, CAMPEÓN.$"

Leg_Text_PistaLugia:
	.string "En la CUEVA ABISMAL, en la sala donde\n"
	.string "dormía KYOGRE, ahora descansa el\l"
	.string "guardián de los mares: LUGIA.\l"
	.string "Necesitarás BUCEO para llegar.$"

Leg_Text_PistaHoOh:
	.string "Unos excursionistas vieron un pájaro\n"
	.string "de siete colores posado en la cima del\l"
	.string "MONTE CENIZO. Dicen que es HO-OH.$"

Leg_Text_PistaGiratina:
	.string "En el último piso del interior del MONTE\n"
	.string "PÍRICO hay una sombra que no pertenece\l"
	.string "a este mundo. Es GIRATINA.$"

Leg_Text_PistaYveltal:
	.string "Sobre la cumbre del MONTE PÍRICO, al\n"
	.string "este de las tumbas, vuela en círculos\l"
	.string "un POKéMON oscuro: YVELTAL.$"

Leg_Text_PistaReshiram:
	.string "En el PASO ARDIENTE, cerca del MONTE\n"
	.string "CENIZO, alguien ha visto unas llamas\l"
	.string "blancas. Sería RESHIRAM.$"

Leg_Text_PistaZekrom:
	.string "Los generadores de NUEVA MALVALONA\n"
	.string "han vuelto a encenderse solos. Dicen\l"
	.string "que dentro está ZEKROM.$"

Leg_Text_PistaKyurem:
	.string "En la sala de hielo de la CUEVA\n"
	.string "CARDUMEN, con la marea baja, hace un\l"
	.string "frío extraño. Allí espera KYUREM.$"

Leg_Text_PistaNecrozma:
	.string "En lo más profundo de la CASCADA\n"
	.string "METEORO brilla una luz que vino del\l"
	.string "espacio. Allí está NECROZMA.$"

Leg_Text_PistaZacian:
	.string "En el BOSQUE PETALIA, en la zona del\n"
	.string "noreste, alguien vio un lobo con una\l"
	.string "espada. Era ZACIAN.$"

Leg_Text_PistaKoraidon:
	.string "En el desierto de la RUTA 111 corre un\n"
	.string "POKéMON enorme entre la arena. Te harán\l"
	.string "falta las GAFAS AISLANTES. Es\l"
	.string "KORAIDON.$"

Leg_Text_PistaMoltres:
	.string "En KANTO, en el último piso de la CALLE\n"
	.string "VICTORIA, arde un ave de fuego:\l"
	.string "MOLTRES.$"

Leg_Text_PistaZapdos:
	.string "En KANTO, dentro de la CENTRAL DE\n"
	.string "ENERGÍA abandonada de la RUTA 10, se\l"
	.string "ven rayos aunque no haya tormenta. Es\l"
	.string "ZAPDOS.$"

Leg_Text_PistaArticuno:
	.string "En KANTO, en el fondo de las ISLAS\n"
	.string "ESPUMA, al sur de CIUDAD FUCSIA, el agua\l"
	.string "se congela sola. Allí vive ARTICUNO.$"

Leg_Text_PistaMewtwo:
	.string "Al norte de CIUDAD CELESTE hay una\n"
	.string "cueva a la que solo entran los\l"
	.string "CAMPEONES. Dentro espera MEWTWO, el\l"
	.string "POKéMON creado en la MANSIÓN de\l"
	.string "CANELA.$"

Leg_Text_PistaHeatran:
	.string "En las ISLAS SETE, en la cima del MONTE\n"
	.string "ASCUAS de ISLA PRIMA, la lava se mueve\l"
	.string "sola. Allí vive HEATRAN. Coge el\l"
	.string "SURCAMAR en el puerto de CIUDAD\l"
	.string "CARMÍN.$"

Leg_Text_PistaPalkia:
	.string "En las ISLAS SETE, en lo más hondo de la\n"
	.string "CUEVA PUNTEADA del VALLE de las RUINAS\l"
	.string "de ISLA EXTA, el espacio se retuerce.\l"
	.string "Allí espera PALKIA.$"
