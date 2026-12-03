import config as c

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

        horario = ler_horario("Horário de entrada (HH:MM): ")
        if horario is None:
            continue
        if horario < c.ABERTURA:
            print("\033[1;31mO estacionamento só abre às 06:00!\033[m")
            continue
        if horario >= c.FECHAMENTO:
            print("\033[1;31mO estacionamento fecha às 22:00!\033[m")
            continue

        c.veiculos_estacionados.append({
            "placa": placa,
            "modelo": modelo,
            "cor": cor,
            "entrada": horario,
        })
        c.total_entradas += 1

        print("\n===== Situação \033[1;37mSmart\033[m\033[1;34mPark\033[m =====")
        print(f"Vagas máximas: {c.VAGAS_MAXIMAS}")
        print(f"Vagas ocupadas: {c.vagas_ocupadas()}")
        print(f"Vagas disponíveis: {c.vagas_disponiveis()}")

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
    if c.vagas_ocupadas() == 0:
        print("\n\033[1;31mNão existem veículos estacionados! "
              "Não é possível registrar uma saída!\033[m")
        return

    print("\n\033[32m-> SAÍDA DE VEÍCULOS SELECIONADO\033[m\n")

    placa = input("Digite a placa do veículo: ").strip().upper()
    veiculo = buscar_veiculo(placa)
    if veiculo is None:
        print("\033[1;31mVeículo não encontrado no estacionamento!\033[m")
        return

    print(f"Veículo: {veiculo['modelo']} {veiculo['cor']}")
    print(f"Entrada registrada às {formatar_horario(veiculo['entrada'])}")

    horario_saida = ler_horario("Horário de saída (HH:MM): ")
    if horario_saida is None:
        return
    if horario_saida <= veiculo["entrada"]:
        print("\033[1;31mA saída precisa ser depois da entrada!\033[m")
        return
    if horario_saida > c.FECHAMENTO:
        print("\033[1;31mO estacionamento fecha às 22:00!\033[m")
        return

    tempo_total = horario_saida - veiculo["entrada"]
    tempo_cobrado = max(tempo_total, 1)   # cobrança mínima de 1 hora
    valor = tempo_cobrado * c.TARIFA_HORA

    # só chega aqui se todas as validações passaram
    c.veiculos_estacionados.remove(veiculo)
    c.total_saidas += 1
    c.faturamento += valor

    print("\n=====================================")
    print("Muito obrigado. Volte sempre!")
    print(f"Tempo de permanência: {tempo_total:.2f} h")
    print(f"Valor: R$ {valor:.2f}")
    print("=====================================\n")
    print("======== \033[1;37mSituação\033[m \033[1;37mSmart\033[m\033[1;34mPark\033[m =========")
    print("\033[1;32mUma vaga foi liberada!\033[m")
    print(f"Vagas ocupadas: {c.vagas_ocupadas()}")
    print(f"Vagas disponíveis: {c.vagas_disponiveis()}")
    print("=====================================\n")