# Alexa-Grok Personal

Skill Alexa para conversar com o Grok (xAI).

## Versões

- `lambda/lambda_function.py`  
  Responses API + `previous_response_id` + web search + memória permanente GitHub (`memory.md`) + progressive response.

- `lambda/lambda_function_bot_webhook.py`  
  Webhook para Grok Bot. Tenta resposta síncrona na Alexa. Se demorar, envia ack e o endpoint de Proactive Events notifica depois.

- `proactive/proactive_events_endpoint.py`  
  Esqueleto de endpoint que recebe a resposta do Bot e dispara notificação via Proactive Events API.

## Memória permanente

Edite `memory.md` com fatos de longo prazo. Configure `GITHUB_TOKEN` na skill.

## Configuração da Proactive Events API

1. No Alexa Developer Console, abra sua skill.
2. Vá em **Build → Permissions**.
3. Habilite **Notifications** (ou adicione via SMAPI/ASK CLI no `skill.json`):
   ```json
   "permissions": [
     {
       "name": "alexa::devices:all:notifications:write"
     }
   ],
   "events": {
     "publications": [
       {
         "eventName": "AMAZON.MessageAlert.Activated"
       }
     ]
   }
   ```
4. Em **Permissions → Alexa Skill Messaging**, copie o **Client Id** e **Client Secret**.
5. Coloque esses valores nas variáveis de ambiente do endpoint de Proactive Events (`ALEXA_CLIENT_ID`, `ALEXA_CLIENT_SECRET`).
6. No app da Alexa, ative as notificações para a skill (necessário para o usuário receber).
7. Faça deploy do endpoint (`proactive_events_endpoint.py`) como Lambda, Cloudflare Worker ou serviço público.
8. Configure o Grok Bot (ou um intermediário) para, quando a resposta estiver pronta, fazer um POST para esse endpoint com:
   ```json
   {
     "user_id": "amzn1.ask.account....",
     "message": "Resposta completa aqui"
   }
   ```

## Account Linking (futuro)

A estrutura básica está documentada em `ACCOUNT_LINKING.md`.  
Não está ativa no código atual. A skill continua usando as variáveis de ambiente (uso pessoal).

## Configuração rápida da skill

1. Crie skill Alexa-hosted (Python), locale **Portuguese (BR)**.
2. Cole o código desejado em `lambda/lambda_function.py` (ou o webhook).
3. Configure as variáveis de ambiente (chaves xAI, GitHub, webhook do Bot).
4. Cole `models/pt-BR.json` no JSON Editor.
5. Build + Deploy.

Mais detalhes em `EXTENSOES.md`.
