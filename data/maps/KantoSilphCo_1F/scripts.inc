@ KantoSilphCo_1F: generado por tools/kanto/convert.py a partir de SilphCo_1F_Frlg. No editar a mano.
KantoSilphCo_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, KantoSilphCo_1F_OnTransition
	.byte 0

KantoSilphCo_1F_EventScript_Obj0::
	msgbox KantoSilphCo_1F_Text_Obj0, MSGBOX_NPC
	end

KantoSilphCo_1F_EventScript_Sign0::
	msgbox KantoSilphCo_1F_Text_Sign0, MSGBOX_SIGN
	end

KantoSilphCo_1F_OnTransition:
	setdynamicwarp MAP_KANTO_SILPH_CO_1F, 22, 3
	end


KantoSilphCo_1F_Text_Obj0:
	.string "¡Socorro! ¡El TEAM ROCKET ha vuelto a\n"
	.string "ocupar el edificio!\p"
	.string "Su jefa, ATENEA, está arriba del todo,\n"
	.string "en el P10, con el PRESIDENTE.$"

KantoSilphCo_1F_Text_Sign0:
	.string "OFICINA CENTRAL DE SILPH S.A.\p"
	.string "PB$"

