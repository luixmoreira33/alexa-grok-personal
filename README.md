# Alexa-Grok Personal (Responses API)

Skill Alexa-hosted para conversar com o Grok usando a **Responses API** da xAI.

## Recursos desta versão
- **Memória longa**: usa `previous_response_id`. A conversa fica armazenada nos servidores da xAI por até 30 dias.
- **Busca na web nativa**: tool `web_search` habilitada.
- Português do Brasil.
- Respostas curtas (para caber no timeout de ~8 segundos da Alexa).
- Comando para limpar a conversa (reseta o `previous_response_id`).

## Configuração
1. Crie a skill Alexa-hosted (Python) com locale **Portuguese (BR)**.
2. Substitua `lambda/lambda_function.py` pelo arquivo deste projeto.
3. Coloque sua chave da xAI em `API_KEY` ou na variável de ambiente `XAI_API_KEY`.
4. Ajuste o `MODEL` se necessário (ex.: `grok-4`, `grok-4-fast`, etc.).
5. Cole o modelo de interação `models/pt-BR.json` no JSON Editor.
6. Build + Deploy.

## Uso
- “Alexa, abrir grok”
- Faça perguntas (ele pode buscar na web quando necessário).
- “Limpar a conversa” reinicia a memória.
- “Parar” sai.

## Limitações
- Timeout da Alexa continua ~8 segundos. Progressive Response não estende o tempo total.
- A memória `previous_response_id` é da conversa com a API, não o histórico do site/app do Grok.
- Busca na web tem custo adicional por chamada na API da xAI.

## Extensões possíveis (não incluídas ainda)
- Memória de longo prazo em repositório GitHub (.md) para fatos permanentes.
- Versão com webhook para Grok Bot.
- Integração com Tuya Cloud ou Home Assistant exposto (não é possível varrer a rede Wi-Fi local direto da skill).

Projeto base atualizado em 2026.
