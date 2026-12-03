# ===== CONSTANTES =====
VAGAS_MAXIMAS = 20
TARIFA_HORA = 5.00
ABERTURA = 6.0
FECHAMENTO = 22.0

# ===== ESTADO DO SISTEMA =====
veiculos_estacionados = []   # lista de dicionários: placa, modelo, cor, entrada
total_entradas = 0
total_saidas = 0
faturamento = 0.0

# ===== VALORES CALCULADOS =====
def vagas_ocupadas():
    return len(veiculos_estacionados)

def vagas_disponiveis():
    return VAGAS_MAXIMAS - vagas_ocupadas()