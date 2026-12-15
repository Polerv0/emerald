#!/usr/bin/env python3
"""Genera data/scripts/exhibicion.inc: el combate de exhibición POLER contra ADRIAN
en Ciudad Algaria (postgame). El jugador elige a quién lleva y combate con su equipo.

Aparece cuando: eres CAMPEÓN de KANTO (FLAG_KANTO_CHAMPION), ya hiciste el último
combate con POLER (VAR_POLER_STATE >= 20) y aún no se ha jugado (FLAG_EXHIBICION_HECHA).
Uso: python3 tools/poler/generar_exhibicion.py  (desde la raíz del repo)."""
import os
import sys

sys.path.insert(0, 'tools/traduccion')
from anchos import ancho  # noqa: E402

MAX = 208


def lineas(parrafo):
    out, cur = [], ''
    for palabra in parrafo.split(' '):
        prueba = (cur + ' ' + palabra).strip()
        if cur and ancho(prueba) > MAX:
            out.append(cur)
            cur = palabra
        else:
            cur = prueba
    out.append(cur)
    return out


def texto(etiqueta, parrafos):
    """parrafos: lista de cadenas; cada una es una pantalla (separadas con \\p)."""
    res = [f'{etiqueta}:']
    for pi, par in enumerate(parrafos):
        ls = lineas(par)
        for li, l in enumerate(ls):
            if li == len(ls) - 1:
                fin = '$' if pi == len(parrafos) - 1 else '\\p'
            else:
                fin = '\\n' if li == 0 else '\\l'
            res.append(f'\t.string "{l}{fin}"')
    return '\n'.join(res) + '\n'


T = {
    'Intro': [
        'POLER: ¡{PLAYER}! ¡Mira quién ha vuelto a ALGARIA!',
        'ADRIAN: Hola otra vez, {PLAYER}. Te dije que nos buscaras aquí.',
        'POLER: ADRIAN es mi mejor amigo. Él me animó a hacerme entrenador...',
        '...y me regaló a BELDUM el día que empecé.',
        'ADRIAN: Y mírale ahora: un METAGROSS variocolor y un rival que es CAMPEÓN.',
        'POLER: ¡Hoy por fin vamos a combatir él y yo en serio!',
        'ADRIAN: Pero queremos pedirte algo, {PLAYER}.',
        'POLER: ¡Que lleves tú a uno de los dos! Con su equipo, todos a nivel 85.',
        'ADRIAN: Solo vale la megaevolución: nada de TERA ni DINAMAX. Y sin usar la MOCHILA.',
    ],
    'Ask': ['¿A quién vas a llevar?'],
    'ChosePoler': [
        'POLER: ¡Sí! ¡Tú y mi METAGROSS juntos! ¡Vamos a por él!',
        'ADRIAN: Dos contra uno, ¿eh? Me parece justo.',
    ],
    'ChoseAdrian': [
        'ADRIAN: Buena elección. Cuida bien de mi SCEPTILE.',
        'POLER: ¡¿Contra mí?! ¡Ni con ADRIAN a tu lado me vas a ganar!',
    ],
    'Confirm': ['¿Empezamos el combate?'],
    'Later': ['POLER: ¡Avísanos cuando estés listo!'],
    # Lleva POLER: el rival es ADRIAN
    'AdrianDefeat': ['ADRIAN: ¡Increíble! POLER... has crecido muchísimo.'],
    'AdrianWin': ['ADRIAN: Aún no, POLER. Pero cada vez estás más cerca.'],
    # Lleva ADRIAN: el rival es POLER
    'PolerDefeat': ['POLER: ¡Argh! ADRIAN sigue estando muy arriba...'],
    'PolerWin': ['POLER: ¡LO HE HECHO! ¡He ganado a ADRIAN!'],
    'WinnerPoler': [
        'POLER: ¡He ganado a ADRIAN! ¡Al que me lo enseñó todo!',
        'ADRIAN: El alumno ha superado al maestro. Estoy orgulloso de ti, POLER.',
    ],
    'WinnerAdrian': [
        'ADRIAN: Buen combate. Pero aún te queda camino, POLER.',
        'POLER: ¡La próxima vez será la mía! Como siempre.',
    ],
    'Goodbye': [
        'ADRIAN: Gracias, {PLAYER}. Ha sido un combate que no olvidaremos.',
        'POLER: ¡Nos vamos a entrenar juntos! ¡Hasta pronto, {PLAYER}!',
    ],
    'OptPoler': ['POLER'],
    'OptAdrian': ['ADRIAN'],
}

SCRIPT = '''@ Generado por tools/poler/generar_exhibicion.py. No editar a mano.
@ Combate de exhibición POLER contra ADRIAN en Ciudad Algaria (postgame).

@ Llamado desde MossdeepCity_OnTransition
Exhibicion_EventScript_MossdeepCheck::
	setflag FLAG_HIDE_EXHIB_POLER
	setflag FLAG_HIDE_EXHIB_ADRIAN
	goto_if_set FLAG_EXHIBICION_HECHA, Exhibicion_EventScript_Return
	goto_if_unset FLAG_KANTO_CHAMPION, Exhibicion_EventScript_Return
	goto_if_lt VAR_POLER_STATE, 20, Exhibicion_EventScript_Return
	clearflag FLAG_HIDE_EXHIB_POLER
	clearflag FLAG_HIDE_EXHIB_ADRIAN
Exhibicion_EventScript_Return:
	return

Exhibicion_EventScript_Talk::
	lock
	faceplayer
	playbgm MUS_ENCOUNTER_ADRIAN, TRUE
	goto_if_set FLAG_TEMP_1, Exhibicion_EventScript_Choose
	msgbox Exhibicion_Text_Intro, MSGBOX_DEFAULT
	setflag FLAG_TEMP_1
Exhibicion_EventScript_Choose:
	message Exhibicion_Text_Ask
	waitmessage
	dynmultichoice 21, 6, TRUE, 2, 0, DYN_MULTICHOICE_CB_NONE, Exhibicion_Text_OptPoler, Exhibicion_Text_OptAdrian
	copyvar VAR_0x8004, VAR_RESULT
	call_if_eq VAR_0x8004, 0, Exhibicion_EventScript_ChosePoler
	call_if_eq VAR_0x8004, 1, Exhibicion_EventScript_ChoseAdrian
	msgbox Exhibicion_Text_Confirm, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Exhibicion_EventScript_Later
	closemessage
	special Exhibicion_Preparar
	goto_if_eq VAR_0x8004, 1, Exhibicion_EventScript_BattleAsAdrian
	trainerbattle_earlyrival TRAINER_ADRIAN_EXHIBICION, RIVAL_BATTLE_HEAL_AFTER, Exhibicion_Text_AdrianDefeat, Exhibicion_Text_AdrianWin
	special Exhibicion_Restaurar
	@ Llevabas a POLER: si has ganado tú, ha ganado POLER
	goto_if_eq VAR_RESULT, TRUE, Exhibicion_EventScript_WinnerAdrian
	goto Exhibicion_EventScript_WinnerPoler

Exhibicion_EventScript_BattleAsAdrian:
	trainerbattle_earlyrival TRAINER_POLER_EXHIBICION, RIVAL_BATTLE_HEAL_AFTER, Exhibicion_Text_PolerDefeat, Exhibicion_Text_PolerWin
	special Exhibicion_Restaurar
	@ Llevabas a ADRIAN: si has ganado tú, ha ganado ADRIAN
	goto_if_eq VAR_RESULT, TRUE, Exhibicion_EventScript_WinnerPoler
	goto Exhibicion_EventScript_WinnerAdrian

Exhibicion_EventScript_WinnerPoler:
	msgbox Exhibicion_Text_WinnerPoler, MSGBOX_DEFAULT
	goto Exhibicion_EventScript_End

Exhibicion_EventScript_WinnerAdrian:
	msgbox Exhibicion_Text_WinnerAdrian, MSGBOX_DEFAULT
Exhibicion_EventScript_End:
	msgbox Exhibicion_Text_Goodbye, MSGBOX_DEFAULT
	closemessage
	fadedefaultbgm
	setflag FLAG_EXHIBICION_HECHA
	removeobject LOCALID_EXHIB_POLER
	removeobject LOCALID_EXHIB_ADRIAN
	release
	end

Exhibicion_EventScript_ChosePoler:
	msgbox Exhibicion_Text_ChosePoler, MSGBOX_DEFAULT
	return

Exhibicion_EventScript_ChoseAdrian:
	msgbox Exhibicion_Text_ChoseAdrian, MSGBOX_DEFAULT
	return

Exhibicion_EventScript_Later:
	msgbox Exhibicion_Text_Later, MSGBOX_DEFAULT
	fadedefaultbgm
	release
	end

'''


def main():
    out = SCRIPT + '\n'.join(texto(f'Exhibicion_Text_{k}', v) for k, v in T.items())
    anchas = [(k, l) for k, v in T.items() for par in v for l in lineas(par) if ancho(l) > MAX]
    if anchas:
        sys.exit('Líneas demasiado anchas: %r' % anchas)
    with open('data/scripts/exhibicion.inc', 'w', encoding='utf-8') as f:
        f.write(out)
    print('Generado data/scripts/exhibicion.inc')


if __name__ == '__main__':
    main()
