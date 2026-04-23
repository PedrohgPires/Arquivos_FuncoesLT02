# Declaração de variaveis 
dir: str = ''
arq: str = ''
file: str = ''
tipo: str = ''
enc: str = ''
linha: str = ''
i: int = 0
n: int = 0
a: int = 0
b: int = 0
termo: int = 0

# Inicio
import os

def main():
    global dir, arq, n, a, b, termo

    dir = '/tmp/exercicios/'
    arq = 'ex37.txt'

    os.makedirs(dir, exist_ok=True)
    os.chmod(dir, 0o744)

    n = int(input("Digite a quantidade de termos: "))

    a = 0
    b = 1

    for i in range(1, n+1, 1):
        if i == 1:
            termo = a
        elif i == 2:
            termo = b
        else:
            termo = a + b
            a = b
            b = termo

        grava(i, termo)

def grava(cont, valor):
    global dir, arq, file, tipo, enc, linha

    file = dir + arq
    linha = str(valor) + '\n'

    if os.path.exists(dir) and os.path.isdir(dir):
        tipo = 'w'
        if os.path.exists(file) and cont > 1:
            tipo = 'a'

        enc = 'utf-8'

        with open(file, tipo, encoding=enc) as f:
            f.write(linha)

if __name__ == '__main__':
    main()

# Fim