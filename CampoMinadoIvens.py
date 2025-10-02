from random import randint
import colorama
import os
import time

colorama.init(autoreset=True)

class C :
    R = colorama.Fore.RED
    G = colorama.Fore.GREEN
    Y = colorama.Fore.YELLOW
    W = colorama.Back.WHITE
    X = colorama.Style.RESET_ALL


def clear() :
    """Limpa a tela do terminal"""
    os.system('cls' if os.name == 'nt' else 'clear')


# Cria um campo minado (Não visual)
def make_tabul(lin : int = 3) -> list :
    tab = []
    
    for c in range(0, lin) :
        tab.append([False] * lin)
    
    return tab


# Cria o campo minado (Visual)
def make_camp(tabul) :
    camp = []
    alfabeto = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    tam = len(tabul) + 1
    
    for count in range(0, tam) :
        camp.append(list(''))
    
    for num1, linha in enumerate(camp) :
        if num1 == 0 :
            linha.append('+')
            for num2 in range(0, tam-1) :
                linha.append(f'{C.Y}{alfabeto[num2]}')
        else :
            linha.append(str(f'{C.Y}{num1}'))
            for num3 in range(0, tam-1) :
                linha.append(f'#')                
    
    return camp


# Coloca uma bomba aleatória
def random_bomb(tab, camp, quant = 1) :    
    for c in range(0, quant) :
        while True :
            x = randint(0, len(tab) - 1)
            y = randint(0, len(tab) - 1)
            if tab[x][y] is False and camp[x+1][y+1] == '#' :
                tab[x][y] = [True]
                break
    
    return tab


# Pega a coordenada do usuário
def pos(tab) :
    alfabeto = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    
    while True :
        while True :
            local = input('\nEscolha aonde irá jogar (Ex: A1)\n')
            if len(local) == 2 :
                break
            else :
                print(f'{C.R}[ ! ] Tente novamente')    
    
        try :
            coord = [[], []]
            for ch in local :
                if ch.isalpha() :
                    coord[0] = alfabeto.index(ch.upper()) + 1
                else :
                    coord[1] = int(ch)
            
            x = coord[1]
            y = coord[0]
            
            if tab[x][y] in ['#', f'{C.R}#'] :
                break
            else :
                print(f'{C.R}[ ! ] Posição inválida')              
        except (ValueError, IndexError, TypeError) :
            print(f'{C.R}[ ! ] Posição inválida')    
    
    return x, y


# Vê as bombas ao redor
def check(bomb, camp):
    for i in range(1, len(camp)):
        for j in range(1, len(camp[0])):
            if camp[i][j] == ' ':
                count = 0
                for dx in [-1, 0, 1]:
                    for dy in [-1, 0, 1]:
                        if dx == 0 and dy == 0:
                            continue
                        bi = i - 1 + dx
                        bj = j - 1 + dy
                        if 0 <= bi < len(bomb) and 0 <= bj < len(bomb[0]):
                            if bomb[bi][bj]:
                                count += 1
                if count > 0:
                    camp[i][j] = count
    return camp


# Detecta se o jogador ganhou
def check_win(camp, tot_mines) :
    casas = 0
    marcas = 0
    for linha in camp :
        casas += linha.count('#')
        marcas += linha.count(f'{C.R}#')
    return (casas + marcas) == tot_mines
        
        
# Mostra um tabuleiro
def show_tab(T : list) :
    for l in T :
        print(*l)


# Jogo completo
def play(tam = 5, tot_minas = 6) :
    minas = make_tabul(tam)
    campo = make_camp(minas)
    show_tab(campo)
    linha, coluna = pos(campo)
    start = time.time( )
     
    for lin in [-1, 0, 1] :
        for col in [-1, 0, 1] :
            if campo[linha+lin][coluna+col] == '#' or campo[linha+lin][coluna+col] == f'{C.R}#'  :
                campo[linha+lin][coluna+col] = ' '
                
    minas = random_bomb(minas, campo, tot_minas)
    clear()
    campo = check(minas, campo)
    show_tab(campo)
    win = False 
    
    while not win :
        linha, coluna = pos(campo)
        
        while True :
                    if campo[linha][coluna] == f'{C.R}#':
                        print(f"""Escolha
                    [ 1 ] Cavar
                    [ 2 ] Desmarcar
                    {C.R}[ 3 ] Cancelar""")
                    else :
                        print(f"""Escolha
                    [ 1 ] Cavar
                    [ 2 ] Marcar
                    {C.R}[ 3 ] Cancelar""")
                    op = input('> ').strip( )
                    if op in ['1', '2', '3'] :
                        break
                    else :
                        print(f'{C.R} [ ! ] Tente novamente')
        if op == '3' :
            continue
        elif op == '2' :
            if campo[linha][coluna] == f'{C.R}#' :
                campo[linha][coluna] = '#'
            else :
                campo[linha][coluna] = f'{C.R}#'
            clear()
            show_tab(campo)
        elif op == '1' :
            if minas[linha-1][coluna-1] == [True] :
                end = time.time( )
                campo[linha][coluna] = f'{C.R}X'
                clear( )
                show_tab(campo)
                print(f'{C.R}[ ! ] VOCÊ PERDEU')
                break
            else :
                campo[linha][coluna] = ' '
                campo = check(minas, campo)
                clear()
                show_tab(campo)
        if check_win(campo, tot_minas) :
            fim = time.time( )
            print(f'{C.G}VOCÊ VENCEU')
            win = True
    return start, end

# Parte "Menu"
def main() :
    while True :
        try :
            tamanho = int(input('Tamanho do tabuleiro: (5 - 9) '))
            if tamanho in [5, 6, 7, 8, 9] :
                break
            else :
                print(f'{C.R}Fora do intervalo')
        except ValueError :
            print(f'{C.R}[ ! ] Tente novamente')
    
    while True :
        try :
            max = ((tamanho**2) - 9)*(3/4)
            minas = int(input(f'Total de minas: (1 - {int(max)}) '))
            if 1 < minas <= int(max) :
                break
            else :
                print(f'{C.R}[ ! ] Fora do intervalo')
        except ValueError :
            print(f'{C.R}[ ! ] Tente novamente')
    clear( )
    inicio, fim = play(tamanho, minas)
    duracao = fim - inicio
    minutos = int(duracao // 60)
    segundos = int(duracao % 60)
    print(f"{C.Y}Tempo total: {minutos:02d}:{segundos:02d}")    

main()