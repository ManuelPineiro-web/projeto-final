from classes import Cargo, Paciente, Funcionario, Medico, Enfermeiro, Administrativo, EnfermeiroChefe, SalaConsulta, SalaCirugia


historico = []

def Cadastrar_Paciente():
    print("Bem vindo a secção de adicionar paciente")
    nome = input("Digite o nome do paciente: ")
    while True:
        idade = input("Digite a idade do paciente: ")
        if idade.isnumeric():
            idade = int(idade)
            break
        else:
            print("A idade deve ser valida!")

    while True:
        numero = input("Digite o numero de utente do paciente: ")
        if numero.isnumeric():
            numero_utente = int(numero)
            break
        else:
            print("O número de utente deve ser valida!")
    novo_paciente = Paciente(nome, idade, numero_utente)
    historico.append(novo_paciente)
    print("Paciente cadrastado com sucesso!")
    input("Pressione ENTER para voltar ao menu...")


def Cadastrar_Funcionario():
    cargo = Pedir_Cargo()
    if cargo == Cargo.Medico:
        novo_funcionario = Cadastrar_Medico()
    print("Bem vindo a secção de adicionar funcionario!")
    nome = input("Digite o nome do funcionario: ")
    while True:
        idade_str = input("Digite a idade do funcionário: ")
        if idade_str.isnumeric():
            idade = int(idade_str)
            break
    else:
        print("A idade deve ser válida!")
    while True:
        salario_str = input("Digite o salário base do funcionário: ")
        if salario_str.isnumeric():
            salario = int(salario_str)
            break
    else:
        print("O salário deve ser válido!")
    novo_funcionario = Funcionario(nome, idade, cargo, salario)
    print("Funcionario cadrastado com sucesso!")
    input("Pressione ENTER para voltar ao menu...")

def Pedir_Cargo():
    print("Cargos:")
    print("1 - Medico")
    print("2 - Enfermeiro")
    print("3 - Administrativo")
    print("4 - Enfermeiro Chefe")
    id_cargo = input("Introduza o id do cargo: ")
    if id_cargo == "1":
        return Cargo.Medico
    elif id_cargo == "2":
            return Cargo.Enfermeiro
    elif id_cargo == "3":
            return Cargo.Administrativo
    elif id_cargo == "4":
            return Cargo.EnfermeiroChefe



def Cadastrar_Medico():
    print("Bem vindo a secção de adicionar o medico!")
    nome = input("Digite o nome do medico: ")
    idade = int(input("Digite a idade do medico: "))
    salario_base = int(input("Digite o salario do medico: "))
    especialidade = input("Digite a especialidade do medico: ")
    novo_medico = Medico(nome, idade, salario_base, especialidade)
    print("Medico cadrastado com sucesso!")
    input("Pressione ENTER para voltar ao menu...")
    
def Cadastrar_Enfermeiro():
    print("Bem vindo à secção de adicionar enfermeiro!")
    nome = input("Digite o nome do enfermeiro: ")
    while True:
        idade_str = input("Digite a idade do enfermeiro: ")
        if idade_str.isnumeric():
            idade_str = int(idade_str)
            break
        else:
            print("A idade deve ser valida!")
    while True:
        salario_str = input("Digite o salário do enfermeiro: ")
        if salario_str.isnumeric():
            salario_base_enfermeiro = int(salario_str)
            break
        else:
            print("O salário deve ser um número válido!")
    while True:
        turno = input("O turno do enfermeiro vai ser de dia? (sim ou nao): ").lower()
        if turno in ["sim", "nao"]:
            break
        else:
            print("Opção inválida! Digite 'sim' ou 'nao'.")
    novo_enfermeiro = Enfermeiro(nome, idade_str, salario_base_enfermeiro, turno)
    print("Enfermeiro cadastrado com sucesso!")
    input("Pressione ENTER para voltar ao menu...")

def Cadastrar_Administrativo():
    print("Bem vindo a secção de adicionar de administrador!")
    nome = input("Digite o nome do administrador: ")
    while True:
        idade_str = input("Digite a idade do administrador: ")
        if idade_str.isnumeric():
            idade_str = int(idade_str)
            break
        else:
            print("A idade deve ser numero!")
    while True:
        salario_base_admin_str = input("Digite o salário do administrador: ")
        if salario_base_admin_str.isnumeric():
            salario_base_admin_str = int(salario_base_admin_str)
            break
        else:
            print("O salário deve ser um numero!")
    setor = input("Digite o setor que o administrador vai estar: ")
    while True:
        horas_str = input("Digite as horas acumuladas do administrador: ")
        if horas_str.isnumeric():
            horas_str = int(horas_str)
            break
        else:
            print("As horas deve ser um numero!")
    novo_administrativo = Administrativo(nome, idade_str, salario_base_admin_str, setor, horas_str)
    print("Administrador cadrastado com sucesso!")
    input("Pressione ENTER para voltar ao menu...")

def Cadastrar_Enfermeiro_chefe():
    print("Bem-vindo à seção de adicionar Enfermeiro Chefe!")
    
    nome = input("Digite o nome do enfermeiro chefe: ")
    
    while True:
        idade_str = input("Digite a idade do enfermeiro chefe: ")
        if idade_str.isnumeric():
            idade = int(idade_str)
            break
        else:
            print("A idade deve ser um número válido!")
    
    while True:
        salario_base_admin_str = input("Digite o salário base administrativo do enfermeiro chefe: ")
        if salario_base_admin_str.isnumeric():
            salario_base_admin = int(salario_base_admin_str)
            break
        else:
            print("O salário deve ser um número válido!")
    
    while True:
        salario_base_enfermeiro_str = input("Digite o salário base de enfermeiro do enfermeiro chefe: ")
        if salario_base_enfermeiro_str.isnumeric():
            salario_base_enfermeiro = int(salario_base_enfermeiro_str)
            break
        else:
            print("O salário deve ser um número válido!")

    turno = ""
    while turno not in ["sim", "nao"]:
        turno = input("O turno do enfermeiro chefe vai ser de dia? (sim/nao): ").lower()
        if turno not in ["sim", "não"]:
            print("Opção inválida! Digite 'sim' ou 'nao'.")
    
    setor = input("Digite o setor que o enfermeiro chefe vai estar: ")
    
    while True:
        bonus_chefia_str = input("Digite o bônus de chefia do enfermeiro chefe: ")
        if bonus_chefia_str.isnumeric():
            bonus_chefia = int(bonus_chefia_str)
            break
        else:
            print("O bônus deve ser um número válido!")

    novo_enfermeiro_chefe = EnfermeiroChefe(
        nome=nome,
        idade=idade,
        salario_base_admin=salario_base_admin,
        salario_base_enfermeiro=salario_base_enfermeiro,
        turno=turno,
        setor=setor,
        bonus_chefia=bonus_chefia
    )
    
    print("Enfermeiro Chefe cadastrado com sucesso!")
    input("Pressione ENTER para voltar ao menu...")

def Gerir_Historico_Paciente():
    if not historico:
        print("Nenhum paciente Regsistrado!")
        input("Pressione ENTER para voltar ao menu...")
        return
    
    print("Selecione o paciente para adicionar histórico:")
    for i, paciente in enumerate(historico):
        print(f"{i + 1}- Nome: {paciente.nome}, Idade: {paciente.idade}, Numero de utente {paciente.numero_utente}")

    escolha = int(input("Escolha o número do paciente: ")) - 1
    
    if escolha < 0 or escolha >= len(historico):
        print("Paciente inválido!")
        return
    
    paciente = historico[escolha]

    problema = input("Digite qual é o problema do paciente: ")
    while True:
        tempo = input("Digite quantos dias o paciente esta com esse problema: ")
        if tempo.isnumeric():
            tempo = int(tempo)
            break
        else:
            print("O problema deve ser numero!")

    paciente.problema = problema
    paciente.tempo = tempo
    paciente.adicionar_registro(f"{problema} - {tempo} dias")

    print("Histórico atualizado com sucesso!")
    input("Pressione ENTER para voltar ao menu...")


def Ver_Historico_Paciente():
    print("Bem vindo a secção de gerir o hsitorico do paciente!")
    for i, Historico_Paciente in enumerate(historico):
        print(f"{i + 1} - Nome: {Historico_Paciente.nome}, Idade: {Historico_Paciente.idade}, Numero de utente: {Historico_Paciente.numero_utente}, Problema: {Historico_Paciente.problema}, Tempo: {Historico_Paciente.tempo} dias")
    input("Pressione ENTER para voltar ao menu...")

def main():
    while True:
        print("-" * 100)
        print("Bem vindo ao Hospital")
        print("Menu:")
        print("1 - Cadastrar novo paciente")
        print("2 - Cadastrar novo funcionário")
        print("3 - Cadastrar médico")
        print("4 - Cadastrar enfermeiro")
        print("5 - Cadastrar administrativo")
        print("6 - Cadastrar enfermeiro chefe")
        print("7 - Gerir histórico de pacientes")
        print("8 - Ver histórico de pacientes")
        print("9 - Sair")

        resp = input("Opção: ")
        if resp == "1": Cadastrar_Paciente()
        elif resp == "2": Cadastrar_Funcionario()
        elif resp == "3": Cadastrar_Medico()
        elif resp == "4": Cadastrar_Enfermeiro()
        elif resp == "5": Cadastrar_Administrativo()
        elif resp == "6": Cadastrar_Enfermeiro_chefe()
        elif resp == "7": Gerir_Historico_Paciente()
        elif resp == "8": Ver_Historico_Paciente()
        elif resp == "9": break
        else:
            print("Opção inválida!")

main()