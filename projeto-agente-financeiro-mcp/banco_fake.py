"""Banco de teste (dados 100% inventados): conta da Esfiharia Layla, cenario de varejo."""
from collections import defaultdict

CONTAS = {
    "cc-001": {"nome": "Conta Corrente Esfiharia Layla", "tipo": "corrente", "saldo": 4820.55},
    "pp-002": {"nome": "Poupanca Reserva", "tipo": "poupanca", "saldo": 12000.00},
}

# Convencao da Plaid: valor positivo = saida (gasto), negativo = entrada.
TRANSACOES = [
    {"id": "t1", "conta": "cc-001", "data": "2026-12-01", "descricao": "Atacado Farinha e Insumos", "categoria": "insumos", "valor": 1250.00},
    {"id": "t2", "conta": "cc-001", "data": "2026-12-02", "descricao": "Vendas do dia (maquininha)", "categoria": "receita", "valor": -2310.40},
    {"id": "t3", "conta": "cc-001", "data": "2026-12-03", "descricao": "Conta de energia", "categoria": "contas fixas", "valor": 480.90},
    {"id": "t4", "conta": "cc-001", "data": "2026-12-04", "descricao": "Taxa do app de delivery", "categoria": "taxas", "valor": 215.30},
    {"id": "t5", "conta": "cc-001", "data": "2026-12-05", "descricao": "Vendas do dia (maquininha)", "categoria": "receita", "valor": -1980.00},
    {"id": "t6", "conta": "cc-001", "data": "2026-12-06", "descricao": "Atacado Carnes", "categoria": "insumos", "valor": 1840.00},
    {"id": "t7", "conta": "cc-001", "data": "2026-12-07", "descricao": "Combustivel entregas", "categoria": "logistica", "valor": 310.00},
    {"id": "t8", "conta": "cc-001", "data": "2026-12-08", "descricao": "Taxa do app de delivery", "categoria": "taxas", "valor": 198.70},
    {"id": "t9", "conta": "cc-001", "data": "2026-12-09", "descricao": "Aluguel do ponto", "categoria": "contas fixas", "valor": 1500.00},
    {"id": "t10", "conta": "pp-002", "data": "2026-12-05", "descricao": "Rendimento mensal", "categoria": "receita", "valor": -96.00},
]


def listar_contas():
    return [{"id": i, **c} for i, c in CONTAS.items()]


def saldo(conta_id):
    if conta_id not in CONTAS:
        raise KeyError(f"conta {conta_id} nao existe")
    return CONTAS[conta_id]["saldo"]


def transacoes(conta_id=None, categoria=None):
    r = [t for t in TRANSACOES if (conta_id is None or t["conta"] == conta_id)
         and (categoria is None or t["categoria"] == categoria)]
    return r


def gastos_por_categoria(conta_id=None):
    """Soma so as saidas (valor positivo), da maior para a menor."""
    soma = defaultdict(float)
    for t in transacoes(conta_id):
        if t["valor"] > 0:
            soma[t["categoria"]] += t["valor"]
    return dict(sorted(((k, round(v, 2)) for k, v in soma.items()), key=lambda kv: -kv[1]))


def maior_gasto(conta_id=None):
    saidas = [t for t in transacoes(conta_id) if t["valor"] > 0]
    return max(saidas, key=lambda t: t["valor"]) if saidas else None
