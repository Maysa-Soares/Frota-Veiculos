import moto
from veiculo import Veiculo
from carro import Carro
from moto import Moto
from caminhao import Caminhao

def exibir_menu():
    print("\n--- MENU ---")
    print("1. Criar Carro")
    print("2. Criar Moto")
    print("3. Criar Caminhão")
    print("4. Ligar todos os veículos")
    print("5. Exibir info de todos os veículos")
    print("6. Sair")
    opcao = input("Escolha uma opção: ")
    return opcao

# Função  carro
def criar_carro():
    marca = input("Digite a marca do carro: ")
    modelo = input("Digite o modelo do carro: ")
    ano = int(input("Digite o ano do carro: "))  # Convertido para int
    num_portas = int(input("Digite o número de portas do carro: "))
    carro = Carro(marca, modelo, ano, num_portas)

    if carro.num_portas == None:
        print("Erro")
        return None
    else:
        return carro

# Função moto
def criar_moto():
    marca = input("Digite a marca da moto: ")
    modelo = input("Digite o modelo da moto: ")
    ano = int(input("Digite o ano da moto: "))  # Convertido para int
    cilindradas = int(input("Digite o número de cilindradas da moto: "))
    moto = Moto(marca, modelo, ano, cilindradas)

    if moto.cilindradas == None:
        print("Erro")
        return None
    else:
        return moto

# Função caminhão
def criar_caminhao():
    marca = input("Digite a marca do caminhão: ")
    modelo = input("Digite o modelo do caminhão: ")
    ano = int(input("Digite o ano do caminhão: "))  # Convertido para int
    capacidade_carga = float(input("Digite a capacidade de carga do caminhão (em toneladas): "))  # Convertido para float
    caminhao = Caminhao(marca, modelo, ano, capacidade_carga)

    if caminhao.capacidade_carga == None:
        print("Erro")
        return None
    else:
        return caminhao

# Função para controlar o programa
def main():
    veiculos = []
    while True:
        opcao = exibir_menu()

        if opcao == '1':
            if criar_carro() == None:
                print("Erro")
            else:
                veiculos.append(criar_carro())
        elif opcao == '2':
            if criar_moto() == None:
                print("Erro")
            else:
                veiculos.append(criar_moto())
        elif opcao == '3':
            if criar_caminhao() == None:
                print("Erro")
            else:
                veiculos.append(criar_caminhao())
        elif opcao == '4':
            for veiculo in veiculos:
                veiculo.ligar()
        elif opcao == '5':
            for veiculo in veiculos:
                veiculo.exibir_info()

        elif opcao == '6':
            print("Saindo...")
            break
        else:
            print("Opção inválida!")

# Inicia o programa
if __name__ == "__main__":
    main()
