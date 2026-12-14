import asyncio, banco_fake as b
import servidor_mcp as s


def test_saldo_e_conta_inexistente():
    assert b.saldo("cc-001") == 4820.55
    try:
        b.saldo("xx")
        assert False
    except KeyError:
        pass


def test_gastos_ignoram_entradas_e_ordenam():
    g = b.gastos_por_categoria("cc-001")
    assert "receita" not in g
    assert list(g)[0] == "insumos" and g["insumos"] == 3090.00


def test_maior_gasto():
    assert b.maior_gasto("cc-001")["id"] == "t6"


def test_servidor_expoe_as_5_ferramentas():
    nomes = {t.name for t in asyncio.run(s.mcp.list_tools())}
    assert nomes == {"listar_contas", "consultar_saldo", "listar_transacoes", "gastos_por_categoria", "maior_gasto"}


def test_ferramenta_via_mcp():
    r = asyncio.run(s.mcp.call_tool("consultar_saldo", {"conta_id": "pp-002"}))
    assert "12000" in str(r)
