# Declaração de variaveis 
dir: str = ''
arq: str = ''
file: str = ''
enc: str = ''
linha: str = ''
numero: int = 0
resultado: int = 0

# Inicio
import os

def main():
    global dir, arq

    dir = '/tmp/exercicios/'
    arq = 'ex37.txt'
    leitura()

def leitura():
    global dir, arq, file, enc, linha, numero, resultado

    file = dir + arq
    enc = 'utf-8'

    if os.path.exists(file):
        with open(file, 'r', encoding=enc) as f:
            for linha in f:
                linha = linha.strip()  # remove \n

                if linha != '':
                    numero = int(linha)
                    resultado = validarImpar(numero)

                    if resultado != -1:
                        print(resultado)

def validarImpar(n):
    if n % 2 != 0:
        return n
    else:
        return -1

if __name__ == '__main__':
    main()

# Fim