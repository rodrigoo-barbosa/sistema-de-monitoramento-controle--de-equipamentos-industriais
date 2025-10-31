TechFactory Systems - Sistema de Monitoramento e Controle de Equipamentos Industriais

Estrutura do projeto:

- techfactory/
  - equipamento.py  # classes Equipamento, RoboIndustrial, EsteiraTransporte
  - setor.py       # classes SetorFabrica e PainelControle
  - sensores.py    # classe abstrata Sensor e implementações
  - simulacao.py   # script de exemplo que integra tudo

Como executar:

1. Certifique-se de ter Python 3.8+ instalado.
2. Execute o script de simulação:

   python -m techfactory.simulacao

O projeto foi desenhado para demonstrar princípios de OOP: encapsulamento, herança,
polimorfismo, agregação e composição, além de uso de classes abstratas com o módulo abc.
