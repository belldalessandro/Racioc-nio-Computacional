import json

# Nome do arquivo onde a coleção vai ficar salva no computador
ARQUIVO_JSON = "colecao_tabuleiros.json"

# ==========================================================
# TRABALHO 2: NOVAS FUNÇÕES DE PERSISTÊNCIA (JSON)
# ==========================================================

def carregar_dados():
    """Tenta ler o arquivo JSON. Se falhar, começa com uma lista vazia."""
    try:
        with open(ARQUIVO_JSON, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
        # Se o arquivo não existir (primeira vez rodando), começa zerado
        return []
    except json.JSONDecodeError:
        # Se o arquivo existir mas estiver corrompido ou vazio
        print("\n[AVISO] Arquivo de dados corrompido ou vazio. Iniciando lista vazia.")
        return []

def salvar_dados(lista_jogos):
    """Grava a lista de jogos no arquivo JSON antes de fechar o programa."""
    try:
        with open(ARQUIVO_JSON, "w", encoding="utf-8") as arquivo:
            json.dump(lista_jogos, arquivo, indent=4, ensure_ascii=False)
        print("\nSua coleção foi salva com sucesso no arquivo local!")
    except Exception:
        print("\n[ERRO] Não foi possível salvar os dados.")

# ==========================================================
# TRABALHO DE RACIOCÍNIO COMPUTACIONAL - ADS
# MEMÓRIA DO PROGRAMA (Agora carregando os dados do JSON)
# ==========================================================
lista_jogos = carregar_dados()

print("=" * 45)
print("     BEM-VINDO AO SEU GESTOR DE JOGOS!     ")
print("=" * 45)
print("Comandos disponíveis: ADD | LIST | QUIT")

# ==========================================================
# LOOP PRINCIPAL DO PROGRAMA
# ==========================================================
while True:
    # Captura o comando, remove espaços e padroniza em maiúsculas
    comando = input("\nDigite um comando: ").strip().upper()

    # COMANDO: QUIT (Modificado para atender a exigência e salvar os dados)
    if comando == "QUIT":
        salvar_dados(lista_jogos)
        print("\nFechando o Gestor de Jogos. Boa jogatina e até logo!")
        break

    # COMANDO: ADD (Adiciona um jogo à lista com tratamento de erro)
    elif comando == "ADD":
        nome_jogo = input("Digite o nome do jogo de tabuleiro comprado: ").strip()
        
        # Validando para o nome não ser enviado vazio
        if not nome_jogo:
            print("ERRO: O nome do jogo não pode ser vazio.")
            continue

        # ROBUSTEZ: try/except para o programa não crashar se digitarem letras no número
        try:
            jogadores = int(input("Digite a quantidade máxima de jogadores: "))
            if jogadores <= 0:
                print("ERRO: A quantidade de jogadores deve ser maior que zero.")
                continue
        except ValueError:
            print("ERRO: Formato inválido. Você deve digitar um número inteiro.")
            continue
        
        # Guardando como dicionário para suportar múltiplos dados no JSON
        dados_jogo = {
            "nome": nome_jogo,
            "jogadores_max": jogadores
        }
        
        # Salvando o dicionário dinamicamente na lista (memória)
        lista_jogos.append(dados_jogo)
        
        print(f"Sucesso! O jogo comprado '{nome_jogo}' foi cadastrado na coleção.")

    # COMANDO: LIST (Lista os jogos salvos)
    elif comando == "LIST":
        # Verifica se a lista está vazia
        if len(lista_jogos) == 0:
            print("Sua prateleira está vazia! Você ainda não cadastrou nenhum jogo comprado.")
        
        # Se não estiver vazia, percorre e numera os jogos
        else:
            print("\n--- MEUS JOGOS COMPRADOS ---")
            contador = 1
            
            # Loop for para varrer a lista de jogos (lendo as chaves do dicionário)
            for jogo in lista_jogos:
                print(f"{contador}. {jogo['nome']} (Até {jogo['jogadores_max']} jogadores)")
                contador += 1  # Incrementa o contador para o próximo item
            print("-" * 25)

    # TRATAMENTO DE COMANDO INVÁLIDO
    else:
        print("Comando inválido! Por favor, digite ADD, LIST ou QUIT.")
