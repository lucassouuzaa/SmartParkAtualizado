import config as c

def consulta_faturamento():
    print("\n========== FATURAMENTO ==========")
    print(f"Faturamento acumulado: R$ {c.faturamento:.2f}")
    print(f"Total de saídas: {c.total_saidas}")
    if c.total_saidas > 0:
        valor_medio = c.faturamento / c.total_saidas
    else:
        valor_medio = 0.0
    print(f"Média por saída: R$ {valor_medio:.2f}")

def tabela_precos():
    print("\n========== TABELA DE PREÇOS ==========")
    print(f"Tarifa por hora: R$ {c.TARIFA_HORA:.2f}")
    for hora in range(1, 6):
        valor = c.TARIFA_HORA * hora
        print(f"{hora} hora(s): R$ {valor:.2f}")