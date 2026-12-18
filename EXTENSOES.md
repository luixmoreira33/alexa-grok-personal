# Notas de extensões (não implementadas no código principal)

## 1. Memória de longo prazo em repositório GitHub (.md)

**Ideia**: a skill lê/escreve um arquivo `memory.md` (ou por usuário) via GitHub API para guardar fatos permanentes (preferências, nomes, rotinas etc.).

**Como fazer**:
- Criar um repo privado.
- Gerar um Personal Access Token com permissão `repo`.
- Na skill, usar a API do GitHub (`GET/PUT /repos/{owner}/{repo}/contents/memory.md`) para ler e atualizar o arquivo.
- Passar o conteúdo relevante no system prompt ou como contexto extra.

**Cuidados**:
- Latência da API do GitHub pode estourar o timeout da Alexa se for chamada em todo turno.
- Melhor usar só para fatos de longo prazo (carregar no início da sessão ou de forma assíncrona).
- Combinar com `previous_response_id` para o histórico da conversa.

## 2. Home Assistant / Tuya / Positivo Inteligente / rede local

A skill da Alexa roda **na nuvem da Amazon**. Ela **não consegue** varrer a sua rede Wi-Fi local.

Opções reais:
- **Tuya Cloud**: se os dispositivos (Tuya, Smart Life, Positivo Inteligente etc.) estiverem vinculados à nuvem Tuya, dá para usar a API oficial do Tuya IoT a partir da skill.
- **Home Assistant exposto**: deixar o HA acessível via HTTPS público (Nabu Casa ou reverse proxy) e usar a Alexa Smart Home skill do HA, ou chamar a API do HA a partir da skill custom.
- **Bridge local**: um serviço rodando na sua rede (ex.: no HA ou num Raspberry) que a skill chama via webhook público.

Não existe forma simples de a skill “descobrir” dispositivos só pela rede Wi-Fi sem algum componente local ou nuvem.

## 3. Timeout da Alexa (~8 segundos)

**Não dá para aumentar**. É limite do lado da Amazon.

Mitigações:
- Respostas curtas no prompt.
- Progressive Response (Alexa fala “estou buscando…” enquanto processa) — melhora a percepção, mas o tempo total continua ~8s.
- Evitar tools pesadas ou múltiplas buscas.
- Em casos extremos, dizer “vou buscar e te aviso” e usar outro mecanismo (notificação, rotina etc.), mas isso é mais complexo.

## 4. Grok Bot webhook

Arquivo `lambda/lambda_function_bot_webhook.py` é um esqueleto.  
Você precisa:
1. Configurar um Grok Bot que exponha um webhook.
2. Colocar a URL no código.
3. Adaptar o parsing da resposta conforme o formato que o bot devolver.
