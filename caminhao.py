from veiculo import Veiculo


class Caminhao(Veiculo):
    def __init__(self, modelo, marca, ano, capacidade_carga):
        self.__capacidade_carga = None
        self._capacidade_carga = capacidade_carga
        super().__init__(marca, modelo, ano)

    # Getters e Setters
    @property
    def capacidade_carga(self):
        return self.__capacidade_carga

    @capacidade_carga.setter
    def capacidade_carga(self, capacidade_carga):
        if capacidade_carga > 16:
            print("Capacidade carga insuficiente")
        else:
            self._capacidade_carga = capacidade_carga


    def ligar(self):
        print(f"Caminhão pesado em movimento")