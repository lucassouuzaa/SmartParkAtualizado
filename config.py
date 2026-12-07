from datetime import datetime

# ===== CONSTANTES =====
VAGAS_MAXIMAS = 20
TARIFA_HORA = 5.00
quantidade_carros: int
ABERTURA = datetime.strptime("6:00", "%H:%M").time()
FECHAMENTO = datetime.strptime("22:00", "%H:%M").time()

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
