from typing import List
from techfactory.equipamento import Equipamento


class SetorFabrica:
    """Representa um setor da fábrica (agregação com equipamentos).

    Observação: os equipamentos existem independentemente do setor (agregação).
    """

    def __init__(self, nome: str):
        self.nome = nome
        self.equipamentos: List[Equipamento] = []

    def adicionar_equipamento(self, equipamento: Equipamento):
        self.equipamentos.append(equipamento)

    def listar_equipamentos(self):
        if not self.equipamentos:
            print(f"Setor {self.nome} não possui equipamentos cadastrados.")
            return
        print(f"Equipamentos no setor {self.nome}:")
        for eq in self.equipamentos:
            eq.exibir_status()


class PainelControle:
    """Painel de controle do setor (composição: painel depende do setor para existir).

    Aqui, o PainelControle cria e mantém uma instância de SetorFabrica internamente,
    representando composição — quando o painel é destruído, o setor também deixa de existir
    neste contexto do painel.
    """

    def __init__(self, nome_setor: str):
        # composição: PainelControle cria o SetorFabrica internamente
        self.setor = SetorFabrica(nome_setor)

    def exibir_informacoes(self):
        print(f"--- Painel do Setor: {self.setor.nome} ---")
        if not self.setor.equipamentos:
            print("Nenhum equipamento associado ao setor.")
            return
        for eq in self.setor.equipamentos:
            eq.exibir_status()
            # exibe sensores se houver
            if hasattr(eq, 'sensores') and eq.sensores:
                print("  Sensores associados:")
                for s in eq.sensores:
                    try:
                        print(f"    - {s.nome}: {s.ler_dados()}")
                    except Exception as e:
                        print(f"    - Erro ao ler sensor {s.nome}: {e}")
