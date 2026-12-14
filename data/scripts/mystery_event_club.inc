.equ GAVE_PROFILE,  VAR_TEMP_1

MysteryEventClub_EventScript_Woman::
	lock
	faceplayer
	goto_if_eq GAVE_PROFILE, TRUE, EventScript_AlreadyGaveProfile
	goto_if_set FLAG_SYS_SET_TRAINER_CARD_PROFILE, EventScript_GivenProfileBefore
	msgbox Text_IdLoveToHearYourProfile
	goto EventScript_AskForProfile
	end

EventScript_AlreadyGaveProfile:
	msgbox Text_TellMoreNextTime
	release
	end

EventScript_AskForProfile:
	message Text_TellMeWhatsYourProfile
	waitmessage
	multichoice 18, 6, MULTI_YESNOINFO_2, FALSE
	switch VAR_RESULT
	case 0, EventScript_AcceptGiveProfile
	case 1, EventScript_DeclineGiveProfile
	case 2, EventScript_ProfileInfo
	case MULTI_B_PRESSED, EventScript_DeclineGiveProfile
	end

EventScript_ProfileInfo:
	msgbox Text_ExplainProfile
	goto EventScript_AskForProfile
	end

EventScript_AcceptGiveProfile:
	msgbox Text_WhatsYourProfile
	closemessage
	goto EventScript_GiveProfile
	end

EventScript_CancelGiveProfile:
	msgbox Text_DecidedNotTo
	release
	end

EventScript_GaveProfile:
	setvar GAVE_PROFILE, TRUE
	setvar VAR_0x8004, 0
	special ShowEasyChatProfile
	waitmessage
	delay 80
	msgbox Text_ProfileSaysSomethingAboutYou
	release
	end

EventScript_DeclineGiveProfile:
	msgbox Text_DontBeLikeThat
	release
	end

EventScript_GivenProfileBefore:
	msgbox Text_HiWeMeetAgain
	goto EventScript_AskForNewProfile
	end

EventScript_AskForNewProfile:
	message Text_ChangeYourProfile
	waitmessage
	multichoice 18, 6, MULTI_YESNOINFO_2, FALSE
	switch VAR_RESULT
	case 0, EventScript_AcceptGiveNewProfile
	case 1, EventScript_DeclineGiveNewProfile
	case 2, EventScript_ProfileInfo2
	@case MULTI_B_PRESSED, EventScript_DeclineGiveNewProfile
	end

EventScript_ProfileInfo2:
	msgbox Text_ExplainProfile
	goto EventScript_AskForNewProfile
	end

EventScript_AcceptGiveNewProfile:
	msgbox Text_WhatAreYouLikeNow
	closemessage
	goto EventScript_GiveProfile
	end

EventScript_DeclineGiveNewProfile:
	msgbox Text_LikeProfileWayItIs
	release
	end

EventScript_GaveSpecialProfile:
	setvar GAVE_PROFILE, TRUE
	setvar VAR_0x8004, 0
	special ShowEasyChatProfile
	waitmessage
	delay 80
	msgbox Text_HeardThatBefore
	release
	end

EventScript_GiveProfile:
	setvar VAR_0x8004, EASY_CHAT_TYPE_PROFILE
	call Common_ShowEasyChatScreen
	lock
	faceplayer
	goto_if_eq VAR_0x8004, 0, EventScript_GaveSpecialProfile
	goto_if_eq VAR_RESULT, FALSE, EventScript_CancelGiveProfile
	goto_if_eq VAR_RESULT, TRUE, EventScript_GaveProfile
	end

Text_IdLoveToHearYourProfile:
	.string "¡Hola, encantado de conocerte!\p"
	.string "…Qué poco amable.\n"
	.string "¿No me devuelves el saludo?\p"
	.string "Venga, háblame de ti.\p"
	.string "¡Me encantaría conocer tu perfil!$"

Text_TellMeWhatsYourProfile:
	.string "Cuéntame algo bueno de ti.\n"
	.string "¿Cuál es tu perfil?$"

Text_ExplainProfile:
	.string "Un perfil se escribe con cuatro\n"
	.string "palabras o locuciones.\p"
	.string "Hay muchísimas palabras para\n"
	.string "elegir para tu perfil.\p"
	.string "Las palabras y locuciones están\n"
	.string "agrupadas en varias categorías.\p"
	.string "Primero elige una categoría y\n"
	.string "luego una palabra o locución.\p"
	.string "…Es más fácil de lo que parece.\n"
	.string "¿Por qué no lo pruebas?$"

Text_WhatsYourProfile:
	.string "What's your profile?$"

Text_DontBeLikeThat:
	.string "Venga… No seas así.\n"
	.string "Cuéntame tu perfil.$"

Text_DecidedNotTo:
	.string "¿Al final no quieres?\n"
	.string "Qué indeciso eres, ¿eh?$"

Text_HiWeMeetAgain:
	.string "Hi!\n"
	.string "We meet again!$"

Text_ChangeYourProfile:
	.string "¿Quieres cambiar tu perfil?$"

Text_WhatAreYouLikeNow:
	.string "¿Cómo eres ahora?\n"
	.string "Me encantaría saberlo.$"

Text_LikeProfileWayItIs:
	.string "Vale, te gusta tu perfil tal\n"
	.string "como está.\p"
	.string "A mí también.$"

Text_ProfileSaysSomethingAboutYou:
	.string "Mmm…\p"
	.string "Tu perfil dice mucho de cómo eres.\p"
	.string "Ahora que te conozco mejor,\n"
	.string "¡somos más amigos que nunca!$"

Text_HeardThatBefore:
	.string "Eso ya lo había oído…\p"
	.string "Creo que mi primo, que vive lejos,\n"
	.string "lo decía siempre.$"

Text_TellMoreNextTime:
	.string "Please tell me more about\n"
	.string "yourself next time!$"
