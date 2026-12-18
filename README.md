# Alexa-Grok Personal

Skill Alexa para Grok (xAI).

## Versões
- `lambda/lambda_function.py` — Responses API + previous_response_id + web_search + memória permanente GitHub + progressive response.
- `lambda/lambda_function_bot_webhook.py` — Webhook para Grok Bot. Tenta devolver a resposta completa na Alexa; se demorar, cai no modo ack.

## Memória permanente
Edite `memory.md` com fatos de longo prazo. Configure `GITHUB_TOKEN` na skill.

## Configuração rápida
1. Skill Alexa-hosted (Python), locale pt-BR.
2. Cole o código desejado.
3. Configure as chaves/variáveis de ambiente.
4. Cole `models/pt-BR.json` no JSON Editor.
5. Build + Deploy.

Mais detalhes em EXTENSOES.md.
