import importlib


def test_import_simulacao():
    # apenas importa o módulo para verificar se não há erros de importação
    mod = importlib.import_module('techfactory.simulacao')
    assert hasattr(mod, 'main')
