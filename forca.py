import random

def jogar_forca():
    """
    Função principal que executa o jogo da forca.
    """
    palavras = ['python', 'programacao', 'desenvolvimento', 'computador', 'algoritmo',
                'inteligencia', 'artificial', 'linguagem', 'software', 'hardware']
    palavra_secreta = random.choice(palavras).lower()
    letras_certas = []
    letras_erradas = []
    tentativas = 6

    print("Bem-vindo ao Jogo da Forca!")
    print("Adivinhe a palavra secreta.")

    while tentativas > 0:
        palavra_mostrada = ""
        for letra in palavra_secreta:
            if letra in letras_certas:
                palavra_mostrada += letra + " "
            else:
                palavra_mostrada += "_ "
        
        print("\nPalavra: ", palavra_mostrada)
        print(f"Você tem {tentativas} tentativas.")
        print("Letras erradas:", " ".join(letras_erradas))

        if "_" not in palavra_mostrada:
            print("\nParabéns! Você adivinhou a palavra secreta:", palavra_secreta)
            break

        tentativa = input("Digite uma letra: ").lower()

        if len(tentativa) != 1 or not tentativa.isalpha():
            print("Por favor, digite apenas uma letra.")
            continue

        if tentativa in letras_certas or tentativa in letras_erradas:
            print("Você já tentou esta letra. Tente outra.")
            continue

        if tentativa in palavra_secreta:
            letras_certas.append(tentativa)
            print("Letra correta!")
        else:
            letras_erradas.append(tentativa)
            tentativas -= 1
            print("Letra incorreta!")

    if "_" in palavra_mostrada:
        print("\nVocê perdeu! A palavra secreta era:", palavra_secreta)

if __name__ == "__main__":
    jogar_forca()