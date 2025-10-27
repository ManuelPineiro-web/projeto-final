from abc import ABC, abstractmethod

class Pessoa(ABC):
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade
        
    @property
    @abstractmethod
    def nome(self):
        pass

    @nome.setter
    @abstractmethod
    def nome(self):
        pass

    @property
    @abstractmethod
    def idade(self):
        pass
    
    @idade.setter
    @abstractmethod
    def idade(self, age):
        pass
    
    
from enum import Enum
class Cargo(Enum):
    Medico = 1
    Enfermeiro = 2
    Administrativo = 3
    EnfermeiroChefe = 4
    
    
class Sala(ABC):
    def __init__(self, numero, capacidade):
        self.numero = numero
        self.capacidade = capacidade
        
    @property
    @abstractmethod
    def numero(self):
        pass

    @numero.setter
    @abstractmethod
    def numero(self):
        pass

    @property
    @abstractmethod
    def capacidade(self):
        pass
    
    @capacidade.setter
    @abstractmethod
    def capacidade(self, age):
        pass

class Paciente(Pessoa):
    def __init__(self, nome, idade, numero_utente):
        super().__init__(nome, idade)
        self._nome = nome
        self._idade = idade
        self._numero_utente = numero_utente
        self.problema = ""
        self.tempo = 0
        self._historico = []

    @property
    def nome(self):
        return self._nome

    @nome.setter
    def nome(self, valor):
        if not valor:
            print("O nome não pode estar vazio!")
        else:
            self._nome = valor

    @property
    def idade(self):
        return self._idade

    @idade.setter
    def idade(self, valor):
        if valor < 0:
            print("A idade não pode ser negativa!")
        else:
            self._idade = valor

    @property
    def numero_utente(self):
        return self._numero_utente

    @property
    def historico(self):
        return self._historico

    @historico.setter
    def historico(self, novo_historico):
        self._historico = novo_historico

    def adicionar_registro(self, novo_registro):
        self._historico.append(novo_registro)

    def mostrar_historico(self):
        if not self._historico:
            print("O registro médico está vazio.")
        else:
            print("Histórico médico:")
            for registro in self._historico:
                print(" -", registro)

    def exibir_informacoes(self):
        print(f"Paciente: {self.nome}, Idade: {self.idade}, Número de utente: {self.numero_utente}")

    
    
class Funcionario(Pessoa):
    def __init__(self, nome, idade, cargo, salario):
        super().__init__(nome, idade)
        self._nome = nome
        self._idade = idade
        self.cargo = cargo
        self._salario = salario

    @property
    def nome(self):
        return self._nome

    @nome.setter
    def nome(self, valor):
        if not valor:
            print("O nome não pode estar vazio!")
        else:
            self._nome = valor

    @property
    def idade(self):
        return self._idade

    @idade.setter
    def idade(self, valor):
        if valor < 0:
            print("A idade não pode ser negativa!")
        else:
            self._idade = valor

    @property
    def salario(self):
        return self._salario

    @salario.setter
    def salario(self, valor):
        if valor >= 0:
            self._salario = valor
        else:
            print("O salário não pode ser negativo!")

class Medico(Funcionario):
    def __init__(self, nome, idade, salario_base, especialidade):
        super().__init__(nome, idade, Cargo.Medico, salario_base) 
        self.salario_base = salario_base
        self._especialidade = especialidade

    @property
    def especialidade(self):
        return self._especialidade
    
    @especialidade.setter
    def especialidade(self, valor):
        if not valor:
            print("A especialidade não pode estar vazia!")
        else:
            self._especialidade = valor

class Enfermeiro(Funcionario):
    def __init__(self, nome, idade, salario_base_enfermeiro, turno):
        super().__init__(nome, idade, Cargo.Enfermeiro, salario_base_enfermeiro)
        self._turno = turno
        self.salario_base_enfermeiro = salario_base_enfermeiro

    @property
    def turno(self):
        return self._turno
    
    @turno.setter
    def turno(self, turno_dia_noite):
        if turno_dia_noite.lower() == "sim":
            self._turno = "dia"
            print("Turno do enfermeiro definido para dia")  
        elif turno_dia_noite.lower() == "não":
            self._turno = "noite"
            print("Turno do enfermeiro definido para noite")  
        else:
            print("Opção inválida!")

class Administrativo(Funcionario):
    def __init__(self, nome, idade, salario_base_admin, setor, horas):
        super().__init__(nome, idade, Cargo.Administrativo, salario_base_admin)
        self.setor = setor
        self.horas = horas
        self.salario_base_admin = salario_base_admin
        
    @property
    def setor(self):
        return self.setor
        
        
    @setor.setter
    def setor(self, setores):
        if not setores:
            print("O setor não pode estar vazio!")
            self.setor = setores
        else:
            print("Setor inserido!")
            
    def registrar_horas(self, horas):
        if horas>=0:
            self.registrar_horas = horas
        else:
            print("A acumulação de horas não pode ser negativa!")
            
    def percentual(self, horas):
        return (self.salario_base_admin * 0.15 + horas) + 3
        
        
class EnfermeiroChefe(Enfermeiro, Administrativo):
    def __init__(self, nome, idade, salario_base_admin, salario_base_enfermeiro, turno, setor, bonus_chefia):
        Enfermeiro.__init__(self, nome, idade, salario_base_enfermeiro, turno)
        Administrativo.__init__(self, nome, idade, salario_base_admin, setor, horas=0)
        self.bonus_chefia = bonus_chefia


        
    @property
    def bonus_chefia(self):
        return self.bonus_chefia
    
    @bonus_chefia.setter
    def bonus_chefia(self, bonus):
        if bonus>=0:
            self.bonus_chefia = bonus
        else:
            print("O o bonus não pode ser negativo!")
            
            
    def percentual(self, bonus_chefia, salario_base_enfermeiro, salario_base_admin):
        return (salario_base_enfermeiro + salario_base_admin + bonus_chefia * 0.20) + 3
        
        

class SalaConsulta(Sala):
    def __init__(self, numero, capacidade, medico_responsavel):
        super().__init__(numero, capacidade)
        self.medico_responsavel = medico_responsavel
        
    @property
    def medico_responsavel(self):
        return self.medico_responsavel
    
    @medico_responsavel.setter
    def medico_responsavel(self, medico):
        self.medico_responsavel = medico

class SalaCirugia(Sala):
    def __init__(self, numero, capacidade):
        super().__init__(numero, capacidade)