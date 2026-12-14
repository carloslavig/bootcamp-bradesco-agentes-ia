# Agente financeiro com MCP: Esfiharia Layla (cenário de varejo)

Chat em português que responde sobre contas, saldos e gastos de uma loja. A IA não inventa números: busca tudo por MCP.
Banco 100% fictício (`banco_fake.py`, convenção da Plaid: valor positivo = saída).

## Chat publicado (Lovable)
App no ar: https://layla-real-talk-finance.lovable.app

![Chat da Layla](print-chat-layla.jpg)

Valores conferidos contra o servidor MCP (saldo total R$ 16.820,55; insumos R$ 3.090,00; maior gasto R$ 1.840,00). O chat usa os mesmos dados ficticios embutidos; nao esta ligado diretamente ao servidor MCP.

## Ferramentas MCP (`servidor_mcp.py`)
`listar_contas`, `consultar_saldo`, `listar_transacoes`, `gastos_por_categoria`, `maior_gasto`.

## Rodar
```
pip install mcp pytest
pytest -q                # 5 testes
python servidor_mcp.py   # servidor STDIO
```
Conectar no Codex/Claude: servidor STDIO com `python <caminho>/servidor_mcp.py`.

## Pluggy e Plaid (passos do desafio que dependem das suas contas)
- Pluggy: adicione servidor Streamable HTTP `https://mcp.pluggy.ai/mcp` (sem chave) e peça "o que é um Item", com fontes.
- Plaid: chaves de Sandbox em Developers > Keys, no ambiente (nunca no repositório), servidor `mcp-server-plaid` via `uvx`.
Este servidor local é o equivalente sem chaves: mesma ideia (MCP como tomada entre IA e dados).

## Prompt para o Lovable (chat publicado)
> Crie um web app de chat em português para a "Esfiharia Layla". Layout simples, tema quente. Uma caixa de mensagem e o histórico.
> O assistente responde só sobre contas, saldos, transações e gastos por categoria, usando os dados que receber da fonte conectada. Se não tiver o dado, diz que não sabe.
> Sugestões clicáveis: "Qual meu saldo?", "Onde mais gastei?", "Qual foi o maior gasto?". Valores em reais. Sem login.
> Use dados de exemplo (mock) vindos do mesmo formato do arquivo `banco_fake.py`.
Mande primeiro no modo chat para tirar dúvidas e depois publique.

## Para entregar
Repositório no GitHub com esta pasta, link do app publicado e prints de 3 respostas do chat.
