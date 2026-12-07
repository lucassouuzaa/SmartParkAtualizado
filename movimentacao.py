import config as c
import metodos as metodo_banco
from datetime import datetime

def ler_horario(mensagem):

    texto = input(mensagem).strip()
    try:
        horas, minutos = texto.split(":")
        horas, minutos = int(horas), int(minutos)
    except ValueError:
        print("\033[1;31mFormato inválido! Use HH:MM (exemplo: 08:30).\033[m")
        return None
    if not (0 <= horas <= 23 and 0 <= minutos <= 59):
        print("\033[1;31mHorário inexistente!\033[m")
        return None
    return horas + minutos / 60

def formatar_horario(horario):
    horas = int(horario)
    minutos = round((horario - horas) * 60)
    return f"{horas:02d}:{minutos:02d}"

def buscar_veiculo(placa):
    for veiculo in c.veiculos_estacionados:
        if veiculo["placa"] == placa:
            return veiculo
    return None


# OPÇÃO 1 (ENTRADA DE VEÍCULOS)
def entrada_veiculos():
    print("\n\033[32m-> ENTRADA DE VEÍCULOS SELECIONADO\033[m")

    while True:
        if c.vagas_disponiveis() == 0:
            print("\n\033[1;31mOops... Vagas esgotadas!\033[m")
            break

        placa = input("\nDigite a placa: ").strip().upper()
        if not placa:
            print("\033[1;31mA placa não pode ficar vazia!\033[m")
            continue
        if buscar_veiculo(placa):
            print("\033[1;31mEsse veículo já está estacionado!\033[m")
            continue

        modelo = input("Modelo do automóvel: ").strip()
        cor = input("Cor do veículo: ").strip()

        texto = input("Horário de entrada (HH:MM):")
        horario_entrada = datetime.strptime(texto, "%H:%M").time()


        if horario_entrada is None:
            continue
        if horario_entrada < c.ABERTURA:
            print("\033[1;31mO estacionamento só abre às 06:00!\033[m")
            continue
        if horario_entrada >= c.FECHAMENTO:
            print("\033[1;31mO estacionamento fecha às 22:00!\033[m")
            continue
        metodo_banco.entrada_veiculos(placa, modelo, cor, horario_entrada)

        quantidade = metodo_banco.contar_veiculos_estacionados()

        print(f"Vagas máximas: {c.VAGAS_MAXIMAS}")
        print(f"Vagas ocupadas: {quantidade}")
        print(f"Vagas disponíveis: {c.VAGAS_MAXIMAS - quantidade}")

        if c.vagas_disponiveis() == 0:
            print("\n\033[1;30mOps... Vagas esgotadas!\033[m\n")
            break

        if not perguntar_continuar():
            break


def perguntar_continuar():
    while True:
        resposta = input("Registrar outro veículo? [1] Sim [2] Não = ").strip()
        if resposta == "1":
            return True
        if resposta == "2":
            return False
        print("\033[1;31mDigite 1 ou 2!\033[m")


# OPÇÃO 2 (SAÍDA DE VEÍCULOS)
def saida_veiculos():

    print("\n\033[32m-> SAÍDA DE VEÍCULOS SELECIONADO\033[m\n")

    metodo_banco.mostrar_veiculos()

    placa = input("Digite a placa do veículo: ").strip().upper()

    veiculo = metodo_banco.buscar_veiculos(placa)

    if veiculo is None:
        print("\033[1;31mVeículo não encontrado no estacionamento!\033[m")
        return

    print(f"\nVeículo: {veiculo['modelo']} {veiculo['cor']}")
    print(f"Placa: {veiculo['placa']}")

    horario_entrada = veiculo["horario_entrada"]
    horario_entrada = horario_entrada.seconds / 3600

    print(f"Entrada registrada às {formatar_horario(horario_entrada)}")

    horario_saida = ler_horario("Horário de saída (HH:MM): ")

    if horario_saida is None:
        return

    if horario_saida <= horario_entrada:
        print("\033[1;31mA saída precisa ser depois da entrada!\033[m")
        return

    if horario_saida > 22:
        print("\033[1;31mO estacionamento fecha às 22:00!\033[m")
        return

    tempo_total = horario_saida - horario_entrada
    tempo_cobrado = max(tempo_total, 1)
    valor = tempo_cobrado * c.TARIFA_HORA

    metodo_banco.saida_veiculos(formatar_horario(horario_saida), placa)

    c.total_saidas += 1
    c.faturamento += valor

    print("\n========== \033[1;31mRESUMO DA SAÍDA\033[m ==========")
    print(f"Veículo: {veiculo['modelo']}")
    print(f"Placa: {placa}")
    print(f"Horário de entrada: {formatar_horario(horario_entrada)}")
    print(f"Horário de saída: {formatar_horario(horario_saida)}")
    print(f"Tempo de permanência: {tempo_total:.2f} horas")
    print(f"Valor a pagar: R$ {valor:.2f}")
    print("=====================================")
