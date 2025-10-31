import random
from abc import ABC, abstractmethod


class Sensor(ABC):
    def __init__(self, nome: str):
        self.nome = nome

    @abstractmethod
    def ler_dados(self):
        raise NotImplementedError

    def calibrar(self):
        print(f"Sensor {self.nome} calibrado com sucesso.")


class SensorTemperatura(Sensor):
    def ler_dados(self):
        # retorna temperatura em °C (simulação)
        return round(random.uniform(15.0, 120.0), 2)


class SensorVibracao(Sensor):
    def ler_dados(self):
        # retorna intensidade de vibração (simulação)
        return round(random.uniform(0.0, 10.0), 3)
