# Declaração de variaveis 
dir: str = ''
arq: str = ''
file: str = ''
enc: str = ''
linha: str = ''
i: int = 0

# Inicio
import os

def main():
    global dir, arq

    dir = '/tmp/exercicios/'
    arq = 'ex31.txt'

    os.makedirs(dir, exist_ok=True)
    os.chmod(dir, 0o744)

    grava()

def grava():
    global dir, arq, file, enc, linha, i

    file = dir + arq
    enc = 'utf-8'

    with open(file, 'w', encoding=enc) as f:
        for i in range(10, 151, 1):
            linha = str(i * i) + '\n'
            f.write(linha)

if __name__ == '__main__':
    main()

# Fim