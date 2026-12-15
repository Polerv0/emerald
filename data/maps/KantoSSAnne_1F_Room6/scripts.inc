@ KantoSSAnne_1F_Room6: generado por tools/kanto/convert.py a partir de SSAnne_1F_Room6_Frlg. No editar a mano.
KantoSSAnne_1F_Room6_MapScripts::
	.byte 0


KantoSSAnne_1F_Room6_EventScript_Woman::
	lock
	faceplayer
	msgbox KantoSSAnne_1F_Room6_Text_Rest, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	playfanfare MUS_HEAL
	waitfanfare
	special HealPlayerParty
	fadescreen FADE_FROM_BLACK
	msgbox KantoSSAnne_1F_Room6_Text_Rested, MSGBOX_DEFAULT
	release
	end


KantoSSAnne_1F_Room6_Text_Rest:
	.string "¡Tienes una cara de agotamiento!\n"
	.string "¿Quieres descansar un ratito?$"

KantoSSAnne_1F_Room6_Text_Rested:
	.string "¡Eso ya es otra cosa! ¡Me encanta ver a\n"
	.string "todo el mundo descansado!$"

