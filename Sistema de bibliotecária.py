import json
import os

ARQUIVO_DADOS = "dados_biblioteca.json" # Define o nome do arquivo JSON onde os dados serão salvos

def carregar_dados(): #Carrega os dados do arquivo JSON, se existir, caso contrário retorna uma lista vazia

    if os.path.exists(ARQUIVO_DADOS):
        try:
            with open(ARQUIVO_DADOS, "r", encoding="utf-8") as arquivo:
                return json.load(arquivo)
        except Exception:
            print("Erro ao ler o arquivo de dados. Iniciando com lista vazia.")
            return []
    return []
 
def salvar_dados(clientes):   # Salva os dados no arquivo JSON
    
    try:
        with open(ARQUIVO_DADOS, "w", encoding="utf-8") as arquivo:
            # indent=4 deixa o arquivo visualmente organizado e fácil de ler
            json.dump(clientes, arquivo, indent=4, ensure_ascii=False)
    except Exception as e:
        print(f"Erro ao salvar os dados: {e}")

def cadastrar_clientes(nome, livros, tempo):
    cliente = {
        'nome': nome,
        'livros': livros,
        'tempo': tempo
    }
    return cliente

def procurar_cliente(clientes, nome):
    for cliente in clientes:
        if cliente['nome'].lower() == nome.lower():
            return cliente
    return None

def listar_clientes(clientes):
    return clientes

# --- PROGRAMA PRINCIPAL ---

# O programa começa carregando os dados salvos anteriormente
clientes = carregar_dados()

while True:
    print("\nBem vindo a Biblioteca! Escolha uma opção:")
    print("1. Cadastrar cliente")
    print("2. Procurar cliente")
    print("3. Listar clientes")
    print("4. Sair")
    
    opcao = input("Digite o número da opção desejada: ")

    match opcao:
        case "1":
            nome = input("Digite o nome do cliente: ")
            livros = [livro.strip() for livro in input("Digite os livros do cliente (separados por vírgula): ").split(",")]
            tempo = input("Digite o tempo de empréstimo (em dias): ")
            
            cliente = cadastrar_clientes(nome, livros, tempo)
            clientes.append(cliente)
            
            # SALVA AUTOMATICAMENTE após cadastrar
            salvar_dados(clientes)
            print(f"\nCliente {nome} cadastrado e salvo com sucesso!")
            
        case "2":
            nome = input("Digite o nome do cliente a ser procurado: ")
            cliente = procurar_cliente(clientes, nome)
            if cliente:
                print(f"\nCliente encontrado: {cliente}")
            else:
                print("\nCliente não encontrado.")
                
        case "3":
            clientes_cadastrados = listar_clientes(clientes)
            if clientes_cadastrados:
                print("\nClientes cadastrados:")
                for cliente in clientes_cadastrados:
                    print(cliente)
            else:
                print("\nNenhum cliente cadastrado.")
                
        case "4":
            print("\nSaindo do programa. Até logo!")
            break
            
        case _:
            print("\nOpção inválida. Por favor, digite um número de 1 a 4.")
