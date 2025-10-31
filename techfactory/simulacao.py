from techfactory.equipamento import RoboIndustrial, EsteiraTransporte, Equipamento
from techfactory.setor import SetorFabrica, PainelControle
from techfactory.sensores import SensorTemperatura, SensorVibracao


def main():
    # criar equipamentos
    robo1 = RoboIndustrial(1, "RoboSoldador-A1", "soldagem")
    esteira1 = EsteiraTransporte(2, "Esteira-Linha1", 1.5)

    # demonstrar ligar/desligar e exibir status
    robo1.ligar()
    esteira1.desligar()

    # demonstrar construtor e encapsulamento do status
    try:
        robo1.status = "operando"  # valor inválido - deve levantar ValueError
    except ValueError as e:
        print(f"Tentativa de atribuir status inválido: {e}")

    # criar sensores
    temp_sensor = SensorTemperatura("TempSensor-01")
    vib_sensor = SensorVibracao("VibSensor-01")

    # associar sensores aos equipamentos (agregação)
    robo1.adicionar_sensor(temp_sensor)
    robo1.adicionar_sensor(vib_sensor)
    esteira1.adicionar_sensor(temp_sensor)  # sensor pode estar associado a vários equipamentos

    # criar setor e adicionar equipamentos (agregação)
    setor_montagem = SetorFabrica("Montagem")
    setor_montagem.adicionar_equipamento(robo1)
    setor_montagem.adicionar_equipamento(esteira1)

    # demonstrar polimorfismo com lista de equipamentos
    print("\n--- Polimorfismo: exibição de status para diferentes tipos ---")
    equipamentos = [robo1, esteira1]
    for eq in equipamentos:
        eq.exibir_status()

    # demonstrar sensores e polimorfismo
    print("\n--- Leitura de sensores (polimorfismo) ---")
    sensores = [temp_sensor, vib_sensor]
    for s in sensores:
        s.calibrar()
        print(f"Leitura {s.nome}: {s.ler_dados()}")

    # criar painel de controle (composição) e mostrar informações
    painel = PainelControle("Montagem")
    # painel tem seu próprio SetorFabrica internamente; aqui mostramos diferença entre
    # agregação e composição:
    # - Agregação: setor_montagem contém equipamentos que existem independentemente
    # - Composição: PainelControle cria seu SetorFabrica interno; se removermos o painel,
    #   o Setor criado pelo painel deixará de existir (no contexto do painel)

    # adicionar equipamentos ao painel (composição)
    painel.setor.adicionar_equipamento(robo1)
    painel.setor.adicionar_equipamento(esteira1)

    print("\n--- Painel de Controle (composição) exibindo informações do setor ---")
    painel.exibir_informacoes()


if __name__ == "__main__":
    main()
