"""Servidor MCP (STDIO) do agente financeiro: o chat so responde com dados vindos daqui."""
from mcp.server.fastmcp import FastMCP
import banco_fake as banco

mcp = FastMCP("agente-financeiro-layla")


@mcp.tool()
def listar_contas() -> list:
    """Lista as contas do banco de teste (id, nome, tipo, saldo)."""
    return banco.listar_contas()


@mcp.tool()
def consultar_saldo(conta_id: str) -> dict:
    """Saldo de uma conta. Ids: cc-001, pp-002."""
    try:
        return {"conta": conta_id, "saldo": banco.saldo(conta_id)}
    except KeyError as e:
        return {"erro": str(e)}


@mcp.tool()
def listar_transacoes(conta_id: str = "", categoria: str = "") -> list:
    """Transacoes, com filtro opcional por conta e categoria. Valor positivo e saida, negativo e entrada."""
    return banco.transacoes(conta_id or None, categoria or None)


@mcp.tool()
def gastos_por_categoria(conta_id: str = "") -> dict:
    """Total gasto por categoria (so saidas), do maior para o menor."""
    return banco.gastos_por_categoria(conta_id or None)


@mcp.tool()
def maior_gasto(conta_id: str = "") -> dict:
    """A maior saida isolada."""
    return banco.maior_gasto(conta_id or None) or {"erro": "sem gastos"}


if __name__ == "__main__":
    mcp.run()
