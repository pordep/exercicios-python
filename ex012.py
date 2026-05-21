carteira = [{"tipo": "Ação", "valor": 1500},
            {"tipo": "FII", "valor": 2000},
            {"tipo": "Ação", "valor": 3000}
            ]

def total_em_acao(carteira):
    total = 0
    for item in carteira:
        if item.get("tipo") == "Ação":
            total += item.get("valor", 0)
    return total

print("Total em Ação:", total_em_acao(carteira))