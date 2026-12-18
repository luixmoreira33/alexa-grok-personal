"""Versão alternativa: skill que envia as perguntas para um webhook de Grok Bot.
Útil quando se quer a memória e o contexto do Bot (mais próximo da conta Grok).
"""
import os
import requests
from xml.sax.saxutils import escape

import ask_sdk_core.utils as ask_utils
from ask_sdk_core.dispatch_components import AbstractExceptionHandler, AbstractRequestHandler
from ask_sdk_core.skill_builder import SkillBuilder

# ========== CONFIGURAÇÃO ==========
WEBHOOK_URL = os.environ.get("GROK_BOT_WEBHOOK", "COLOQUE_A_URL_DO_WEBHOOK_DO_SEU_BOT_AQUI")
TIMEOUT = (2, 6)

TEXTS = {
    "welcome": "Modo Grok Bot ativado. Pode falar.",
    "reprompt": "Pode perguntar ou dizer parar.",
    "error": "Não consegui falar com o bot. Tente de novo.",
    "timeout": "O bot demorou demais. Tente de novo.",
    "no_url": "Falta configurar a URL do webhook.",
}


def ask_bot(message: str) -> str:
    if not WEBHOOK_URL or WEBHOOK_URL.startswith("COLOQUE"):
        return TEXTS["no_url"]
    try:
        r = requests.post(
            WEBHOOK_URL,
            json={"message": message},
            timeout=TIMEOUT,
        )
        r.raise_for_status()
        data = r.json()
        # Adapte conforme o formato que o seu bot devolve
        return data.get("reply") or data.get("text") or data.get("response") or TEXTS["error"]
    except requests.exceptions.Timeout:
        return TEXTS["timeout"]
    except Exception:
        return TEXTS["error"]


class LaunchRequestHandler(AbstractRequestHandler):
    def can_handle(self, handler_input):
        return ask_utils.is_request_type("LaunchRequest")(handler_input)

    def handle(self, handler_input):
        return (
            handler_input.response_builder
            .speak(TEXTS["welcome"])
            .ask(TEXTS["reprompt"])
            .response
        )


class QueryIntentHandler(AbstractRequestHandler):
    def can_handle(self, handler_input):
        return ask_utils.is_intent_name("QueryIntent")(handler_input)

    def handle(self, handler_input):
        slots = handler_input.request_envelope.request.intent.slots
        query = slots.get("query")
        question = (query.value if query and query.value else "").strip()
        if not question:
            return handler_input.response_builder.speak("Não entendi.").ask(TEXTS["reprompt"]).response

        answer = ask_bot(question)
        return (
            handler_input.response_builder
            .speak(escape(answer))
            .ask(TEXTS["reprompt"])
            .response
        )


class HelpIntentHandler(AbstractRequestHandler):
    def can_handle(self, handler_input):
        return ask_utils.is_intent_name("AMAZON.HelpIntent")(handler_input)

    def handle(self, handler_input):
        return handler_input.response_builder.speak("Pergunte o que quiser ao Grok Bot.").ask(TEXTS["reprompt"]).response


class CancelOrStopIntentHandler(AbstractRequestHandler):
    def can_handle(self, handler_input):
        return ask_utils.is_intent_name("AMAZON.CancelIntent")(handler_input) or ask_utils.is_intent_name("AMAZON.StopIntent")(handler_input)

    def handle(self, handler_input):
        return handler_input.response_builder.speak("Até logo.").response


class FallbackIntentHandler(AbstractRequestHandler):
    def can_handle(self, handler_input):
        return ask_utils.is_intent_name("AMAZON.FallbackIntent")(handler_input)

    def handle(self, handler_input):
        return handler_input.response_builder.speak("Não entendi.").ask(TEXTS["reprompt"]).response


class CatchAllExceptionHandler(AbstractExceptionHandler):
    def can_handle(self, handler_input, exception):
        return True

    def handle(self, handler_input, exception):
        return handler_input.response_builder.speak(TEXTS["error"]).ask(TEXTS["reprompt"]).response


sb = SkillBuilder()
sb.add_request_handler(LaunchRequestHandler())
sb.add_request_handler(QueryIntentHandler())
sb.add_request_handler(HelpIntentHandler())
sb.add_request_handler(CancelOrStopIntentHandler())
sb.add_request_handler(FallbackIntentHandler())
sb.add_exception_handler(CatchAllExceptionHandler())

lambda_handler = sb.lambda_handler()
