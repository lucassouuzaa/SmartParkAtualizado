import config as c

def consulta_vagas():
    percentual = (c.vagas_ocupadas() / c.VAGAS_MAXIMAS) * 100
    print("\n========== CONSULTA DE VAGAS ==========")
    print(f"Capacidade total: {c.VAGAS_MAXIMAS}")
    print(f"Vagas ocupadas: {c.vagas_ocupadas()}")
    print(f"Vagas disponíveis: {c.vagas_disponiveis()}")
    print(f"Percentual de ocupação: {percentual:.2f}%")

def relatorio_movimentacoes():
    print("\n========== RELATÓRIO DE MOVIMENTAÇÕES ==========")
    print(f"Total de entradas: {c.total_entradas}")
    print(f"Total de saídas: {c.total_saidas}")
    print(f"Veículos estacionados: {c.vagas_ocupadas()}")
    print(f"Faturamento acumulado: R$ {c.faturamento:.2f}")

    if c.veiculos_estacionados:
        print("\nVeículos no pátio:")
        for v in c.veiculos_estacionados:
            print(f" - {v['placa']} | {v['modelo']} | {v['cor']}")