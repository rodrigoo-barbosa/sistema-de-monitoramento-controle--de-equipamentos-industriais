from typing import List, Optional


class Equipamento:
    """Representa um equipamento industrial.

    Atributos:
        id (int): identificador único
        nome (str): nome do equipamento
        tipo (str): tipo do equipamento
        _status (str): status privado ("ativo", "inativo", "em manutenção")
        sensores (List): lista de sensores associados (pode ficar vazia)
    """

    STATUS_VALIDOS = {"ativo", "inativo", "em manutenção"}

    def __init__(self, id: int, nome: str, tipo: str, status: str = "inativo"):
        self.id = id
        self.nome = nome
        self.tipo = tipo
        self._status = None
        self.sensores: List = []
        self.status = status  # usa o setter para validar

    # encapsulamento do status
    @property
    def status(self) -> str:
        return self._status

    @status.setter
    def status(self, valor: str):
        if valor not in self.STATUS_VALIDOS:
            raise ValueError(f"Status inválido: {valor}. Status válidos: {self.STATUS_VALIDOS}")
        self._status = valor

    def ligar(self):
        self.status = "ativo"
        print(f"{self.nome} ligado. Status: {self.status}")

    def desligar(self):
        self.status = "inativo"
        print(f"{self.nome} desligado. Status: {self.status}")

    def exibir_status(self):
        print(f"Equipamento: {self.nome} | Tipo: {self.tipo} | Status: {self.status}")

    def adicionar_sensor(self, sensor):
        self.sensores.append(sensor)


class RoboIndustrial(Equipamento):
    def __init__(self, id: int, nome: str, capacidade_operacao: str, status: str = "inativo"):
        super().__init__(id, nome, "RoboIndustrial", status)
        self.capacidade_operacao = capacidade_operacao

    def exibir_status(self):
        print(f"Robô: {self.nome} | Capacidade: {self.capacidade_operacao} | Status: {self.status}")


class EsteiraTransporte(Equipamento):
    def __init__(self, id: int, nome: str, velocidade: float, status: str = "inativo"):
        super().__init__(id, nome, "EsteiraTransporte", status)
        self.velocidade = velocidade

    def exibir_status(self):
        print(f"Esteira: {self.nome} | Velocidade: {self.velocidade} m/s | Status: {self.status}")
