# Account Linking (estrutura básica para o futuro)

Este documento descreve como adicionar Account Linking à skill para que cada usuário use as próprias credenciais (chave xAI, webhook do Grok Bot, etc.).

**Status atual**: não implementado / não ativado. Uso pessoal com variáveis de ambiente.

## Por que Account Linking?

Sem Account Linking, todas as requisições usam as mesmas credenciais configuradas na skill.  
Com Account Linking, cada usuário autoriza a própria conta e a skill armazena o token dele.

## Passos gerais (quando for implementar)

1. **No Alexa Developer Console**
   - Vá em **Build → Account Linking**.
   - Escolha o tipo: **Auth Code Grant** (recomendado) ou **Implicit Grant**.
   - Configure:
     - Authorization URI
     - Access Token URI
     - Client ID e Client Secret
     - Scopes necessários
   - Ative **Allow users to enable skill without account linking** se quiser que funcione mesmo sem vincular (fallback).

2. **Backend de autorização**
   Você precisará de um servidor (ou serviço) que:
   - Mostre a tela de login / autorização
   - Troque o authorization code por access token
   - Armazene o token associado ao `userId` da Alexa

3. **Na skill (código)**
   - Verificar se o usuário está vinculado (`handler_input.request_envelope.context.system.user.access_token`)
   - Se não estiver, pedir para vincular (`LinkAccount` card)
   - Usar o `access_token` do usuário nas chamadas à API xAI / webhook

## Esqueleto de código (não ativo)

No handler principal, algo assim:

```python
def get_user_token(handler_input):
    try:
        return handler_input.request_envelope.context.system.user.access_token
    except Exception:
        return None

def request_account_linking(handler_input):
    return (
        handler_input.response_builder
        .speak("Para usar o Grok com a sua conta, vincule a skill no app da Alexa.")
        .set_card(ask_sdk_model.ui.LinkAccountCard())
        .response
    )
```

## Onde armazenar os tokens

Opções comuns:
- DynamoDB (mais comum em skills Alexa)
- Banco simples
- O próprio Grok Bot / backend que você controlar

## Observações

- Account Linking não é obrigatório para uso pessoal.
- Para a API da xAI, normalmente se usa uma chave de API. Account Linking faria mais sentido se você criar um backend intermediário que gere/valide chaves por usuário.
- Proactive Events continuam funcionando por `user_id` independentemente do Account Linking.

## Quando quiser ativar

1. Crie o fluxo de OAuth no seu backend.
2. Configure no Developer Console.
3. Ative a lógica no código da skill.
4. Teste com uma conta de desenvolvimento.

Documentação oficial:  
https://developer.amazon.com/en-US/docs/alexa/account-linking/understand-account-linking.html
