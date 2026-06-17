import datetime

from consultas.cep import buscar_cep
from consultas.clima import buscar_clima 
from datetime import datetime

def salvar_historico(tipo, valor, resultado):
    with open("historico.txt", 'a', encoding='utf-8') as arquivo:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        arquivo.write(f"{timestamp} - {tipo}: {valor} - Resultado: {resultado}\n")

def main():
    print("Bem-vindo ao sistema de consultas!")
    while True:
        print("\nO que você gostaria de fazer?")
        print("1. Buscar CEP")
        print("2. Buscar Clima")
        print("3. Ver histórico de consultas")
        print("4. Sair")

        opcao = input("Digite o número da opção desejada: ").strip()
        if opcao == '1':
            cep = input("Digite o CEP que deseja buscar: ").strip()
            dados = buscar_cep(cep)
            if dados:
                print(f"\n Resultado da busca por CEP: ")
                print(f" Logradouro: {dados['logradouro']}\n")
                print(f" Bairro: {dados['bairro']}\n")
                print(f" Cidade: {dados['localidade']}\n")
                print(f" UF: {dados['uf']}\n")

                resultado = f"{dados['logradouro']}, {dados['bairro']}, {dados['localidade']}, {dados['uf']}"
                salvar_historico("CEP", cep, resultado)
            else:
                print(f"CEP {cep} não encontrado. Por favor, verifique o número e tente novamente.")
        elif opcao == '2':
            cidade = input("Digite a cidade para buscar o clima: ").strip()
            dados = buscar_clima(cidade)
            if dados:
                print(f" \n Clima em {dados['name']}:")
                print(f" Temperatura: {dados['main']['temp']}°C")
                print(f" Descrição: {dados['weather'][0]['description']}")

                resultado = f" Temperatura: {dados['main']['temp']}°C, Descrição: {dados['weather'][0]['description']}"
                salvar_historico("Clima", cidade, resultado)
            else:
                print(f"Cidade {cidade} não encontrada. Por favor, verifique o nome e tente novamente.")

        elif opcao == '3':
            try:
                with open("historico.txt", 'r', encoding='utf-8') as arquivo:
                    historico = arquivo.readlines()
                    if historico:
                        print("\nHistórico de consultas:")
                        for linha in historico:
                            print(linha.strip())
                    else:
                        print("Nenhuma consulta registrada no histórico.")
            except FileNotFoundError:
                print("Nenhuma consulta registrada no histórico.")
        elif opcao == '4':
            print("Obrigado por usar o sistema de consultas!. Até logo.")
            break
        else:
            print("Opção inválida. Por favor, escolha 1, 2, 3 ou 4.")
if __name__ == "__main__":
    main()
