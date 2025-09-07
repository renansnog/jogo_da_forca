# import da biblioteca requests para buscar palavras da internet.
import requests

def obter_palavra_aleatoria():
    url = "http://papalavras-server.herokuapp.com/words/random/"
    try:
        resposta = requests.get(url)
        if resposta.status_code == 200:
            dados = resposta.json()
            return dados['word'].upper()
        else:
            print("Erro ao buscar palavra. Usando palavra padrão.")
            return "DEFAULT"
    except Exception as e:
        print("Erro de conexão:", e)
        return "DEFAULT"


#função para dica da palavra aleatória
def obter_dica(palavra):
    url = f"https://significado.herokuapp.com/{palavra.lower()}"
    try:
        resposta = requests.get(url)
        if resposta.status_code == 200:
            dados = resposta.json()
            if dados and 'meanings' in dados[0]:
                return dados[0]['meanings'][0]
        return "Sem dica disponível."
    except Exception as e:
        print("Erro ao buscar dica:", e)
        return "Erro ao buscar dica."


# função principal do jogo
def jogar(palavraSecreta, letras_descobertas, tentativas, letras_erradas):
    while tentativas > 0 and '_' in letras_descobertas:
        print('\nPalavra:', ' '.join(letras_descobertas).upper())
        print('Tentativas restantes:', tentativas)
        print('Letras erradas:', ', '.join(letras_erradas).upper())

        chute = input('Digite uma letra: ').upper()

        if not chute.isalpha() or len(chute) != 1:
            print("Digite apenas uma letra válida.")
            continue

        if chute in letras_descobertas or chute in letras_erradas:
            print("Você já tentou essa letra. Tente outra.")
            continue

        if chute in palavraSecreta:
            for i, letra in enumerate(palavraSecreta):
                if letra == chute:
                    letras_descobertas[i] = chute
        else:
            if chute not in letras_erradas:
                letras_erradas.append(chute)
                tentativas -= 1

    return tentativas


# Variáveis para escolha da palavra e dica da palavra
palavraSecreta = obter_palavra_aleatoria()
dica = obter_dica(palavraSecreta)

# Variáveis
letras_descobertas = ['_' for _ in palavraSecreta]
tentativas = 10
letras_erradas = []

# Visualização da palavra secreta
print("\nDica da palavra:", dica)

# Chamando função principal para o jogo
tentativas = jogar(palavraSecreta, letras_descobertas, tentativas, letras_erradas)

# Mensagem final
if '_' not in letras_descobertas:
    print('\nParabéns! Você acertou a palavra:', palavraSecreta.upper())
else:
    print('\nGame over! A palavra era:', palavraSecreta.upper())