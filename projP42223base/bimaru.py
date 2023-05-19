#FAZER AS LINHAS E AS COLUNAS A 0 FICAREM CHEIAS DE AGUA.


# bimaru.py: Template para implementação do projeto de Inteligência Artificial 2022/2023.
# Devem alterar as classes e funções neste ficheiro de acordo com as instruções do enunciado.
# Além das funções e classes já definidas, podem acrescentar outras que considerem pertinentes.

# Grupo 00:
# 00000 Nome1
# 00000 Nome2

import numpy as np
import sys
from uu import Error
from search import (
    Problem,
    Node,
    astar_search,
    breadth_first_tree_search,
    depth_first_tree_search,
    greedy_search,
    recursive_best_first_search,
)

#------- Global Variables -------#

LIM_MIN = 0
LIM_MAX = 9
COMPLETED = 11
HORIZONTAL = 0
VERTICAL = 1


class BimaruState:
    state_id = 0

    def __init__(self, board):
        self.board = board
        self.id = BimaruState.state_id
        BimaruState.state_id += 1

    def __lt__(self, other):
        return self.id < other.id
    
    def vertical_4(self, x, y):
        self.board.insertTile(self.board, x, y, 4, VERTICAL)
        self.board.clear(self.board)

    def horizontal_4(self, x:int, y:int):
        self.board.insertTile(self.board, x, y, 4, HORIZONTAL)
        self.board.clear(self.board)

    def vertical_3(self, x:int, y:int):
        self.board.insertTile(self.board, x, y, 3, VERTICAL)
        self.board.clear(self.board)
     

    def horizontal_3(self, x:int, y:int):
        self.board.insertTile(self.board, x, y, 3, HORIZONTAL)
        self.board.clear(self.board)
        

    def vertical_2(self, x:int, y:int):
        self.board.insertTile(self.board, x, y, 2, VERTICAL)
        self.board.clear(self.board)
        

    def horizontal_2(self, x:int, y:int):
        self.board.insertTile(self.board, x, y, 2, HORIZONTAL)
        self.board.clear(self.board)

        

    def insert_1(self, x:int, y:int):
        self.board.insertTile(self.board, x, y, 1, VERTICAL)
        self.board.clear(self.board)
    
        

    # TODO: outros metodos da classe


class Board:
    """Representação interna de um tabuleiro de Bimaru."""

    def __init__(self) -> None:
        self.rows = []
        self.columns = []
        self.config = []

    def get_value(self, row: int, col: int) -> str:
        """Devolve o valor na respetiva posição do tabuleiro."""
        if row > 9 or col > 9 or self.config[row][col] == ".":
            return None
        else:
            return self.config[row][col]

    def adjacent_vertical_values(self, row: int, col: int) -> (str, str):       # Qnd sai fora dos limites, queres meter "Out of Bonds"? (De momento esta "None")
        """Devolve os valores imediatamente acima e abaixo,
        respectivamente.
        -> Tuplo = (acima, baixo)"""
        if LIM_MIN <= row <= LIM_MAX and LIM_MIN <= col <= LIM_MAX:
            if row == LIM_MIN:
                return (None, self.get_value(self, row+1,col))
            elif row == LIM_MAX:
                return (self.get_value(self, row-1,col), None)
            else:
                return (self.get_value(self, row-1,col), self.get_value(self, row+1,col))
        else:
            return Error

    def adjacent_horizontal_values(self, row: int, col: int) -> (str, str):       # Qnd sai fora dos limites, queres meter "Out of Bonds"? (De momento esta "None")
        """Devolve os valores imediatamente à esquerda e à direita,
        respectivamente.
        -> Tuplo = (esquerda, direita)"""
        if LIM_MIN <= row <= LIM_MAX and LIM_MIN <= col <= LIM_MAX:
            if col == LIM_MIN:
                return (None, self.get_value(self, row+1,col))
            elif col == LIM_MAX:
                return (self.get_value(self, row-1,col), None)
            else:
                return (self.get_value(self, row-1,col), self.get_value(self, row+1,col))
        else:
            return Error

    def __str__(self) -> str:
        for x in range (10):
            for y in range (10):
                if (self.get_value(self, x, y) == None):
                    print("none", end="")
                else:
                    print(self.get_value(self, x, y), end="")
            print("\n")

    def insertTile(self, x:int, y:int, length:int, orientation:int):
        if orientation == VERTICAL:
            for i in range(length):
                if self.config[x+i][y] == None:
                    if length == 1:
                        self.config[x+i][y] = "c"
                        self.decrease_space(self, x+i, y)

                    elif i == 0:
                        self.config[x+i][y] = "t"
                        self.decrease_space(self, x+i, y)
                    
                    elif i == length - 1:
                        self.config[x+i][y] = "b"
                        self.decrease_space(self, x+i, y)
                        
                    else:
                        self.config[x+i][y] = "m"
                        self.decrease_space(self, x+i, y)

            self.clear_around(self, x, y, length, VERTICAL) 
            

        if orientation == HORIZONTAL:
            for i in range(length):
                if self.config[x][y+i] == None:
                    if i == 0:
                        self.config[x][y+i] = "l"
                        self.decrease_space(self, x, y+i)
                    elif i == length - 1:
                        self.config[x][y+i] = "r"
                        self.decrease_space(self, x, y+i)
                    else:
                        self.config[x][y+i] = "m"
                        self.decrease_space(self, x, y+i)
            
            self.clear_around(self, x, y, length, HORIZONTAL) 


    def decrease_space(self, x:int, y:int):
        self.rows[x] -= 1
        self.columns[y] -= 1

    

#EM VEZ DE CHECKAR TUDO, E PARA CHECKAR SO AS LINHAS E COLUNAS QUE O BARCO ATRAVESSA
    def clear(self):
        for i in range(10):
            if self.rows[i] == 0:
                self.rows[i] = COMPLETED
                for j in range(10):
                    if self.get_value(self, i, j) == None:
                        self.config[i][j] = "."
                        
            if self.columns[i] == 0:
                self.columns[i] = COMPLETED
                for j in range(10):
                    if self.get_value(self, j, i) == None:
                        self.config[j][i] = "."
                
    def clear_around(self, x:int, y:int, length:int, orientation:int):
        if orientation == HORIZONTAL:
            for i in range(3):
                for j in range(length+2):
                    if(self.get_value(self,x+i-1, y+j-1) == None):
                        self.config[x+i-1][y+j-1] = "."

        elif orientation == VERTICAL:
            for i in range(length+2):
                for j in range(3):
                    if(self.get_value(self,x+i-1, y+j-1) == None):
                        self.config[x+i-1][y+j-1] = "."


        

    


    @staticmethod
    def parse_instance():        
        """Lê o test do standard input (stdin) que é passado como argumento
        e retorna uma instância da classe Board.

        Por exemplo:
            $ python3 bimaru.py < input_T01

            > from sys import stdin
            > line = stdin.readline().split()
        """
        rows = sys.stdin.readline().replace("\n", "").split("\t")
        rows.pop(0)
        rows = [eval(x) for x in rows]
        
        columns = sys.stdin.readline().replace("\n", "").split("\t")
        columns.pop(0)
        columns = [eval(x) for x in columns]
        
        max = int(sys.stdin.readline())

        config = [[None, None, None, None, None, None, None, None, None, None],
                  [None, None, None, None, None, None, None, None, None, None],
                  [None, None, None, None, None, None, None, None, None, None],
                  [None, None, None, None, None, None, None, None, None, None],
                  [None, None, None, None, None, None, None, None, None, None],
                  [None, None, None, None, None, None, None, None, None, None],
                  [None, None, None, None, None, None, None, None, None, None],
                  [None, None, None, None, None, None, None, None, None, None],
                  [None, None, None, None, None, None, None, None, None, None],
                  [None, None, None, None, None, None, None, None, None, None]]
        
        for i in range(max):
            hint = sys.stdin.readline().replace("\n", "").split("\t")
            config[int(hint[1])][int(hint[2])] = hint[3]
        
        inputBoard = Board
        inputBoard.rows = rows
        inputBoard.columns = columns
        inputBoard.config = config

        return inputBoard      



    # TODO: outros metodos da classe

    """  
        hints = []
        for x in range(int(sys.stdin.readline())):
            hint = sys.stdin.readline().replace("\n", "").split("\t")
            hint.pop(0)
            hint = [eval(hint[x]) for x in range(2)] + [hint[2]]
            hints += [hint]
    """

class Bimaru(Problem):
    def __init__(self, board: Board):
        """O construtor especifica o estado inicial."""
        self.initial = BimaruState(board)

        
        # TODO
        pass

    def actions(self, state: BimaruState):
        """Retorna uma lista de ações que podem ser executadas a
        partir do estado passado como argumento."""
        return ["horizontal_four", "vertical_four", "horizontal_three", "vertical_three", "horizontal_two", "vertical_two", "horizontal_one", "vertical_one"]
        # TODO
        pass

    def result(self, state: BimaruState, action):
        """Retorna o estado resultante de executar a 'action' sobre
        'state' passado como argumento. A ação a executar deve ser uma
        das presentes na lista obtida pela execução de
        self.actions(state)."""
        if action == "horizontal_four":
            return state.horizontal_4()
        elif action == "vertical_four":
            return state.vertical_4()
        elif action == "horizontal_three":
            return state.horizontal_3()
        elif action == "vertical_three" :
            return state.vertical_3()
        elif action == "horizontal_two":
            return state.horizontal_2()
        elif action == "vertical_two" :
            return state.vertical_2()
        elif action == "horizontal_one":
            return state.horizontal_1()
        elif action == "vertical_one" :
            return state.vertical_1()
        # TODO
        pass

    def goal_test(self, state: BimaruState):
        """Retorna True se e só se o estado passado como argumento é
        um estado objetivo. Deve verificar se todas as posições do tabuleiro
        estão preenchidas de acordo com as regras do problema."""
        for i in range(10):
            if state.board.rows[i] != COMPLETED or state.board.columns[i] != COMPLETED:
                return False
        return True

        # TODO
        pass

    def h(self, node: Node):
        """Função heuristica utilizada para a procura A*."""
        # TODO
        pass

    # TODO: outros metodos da classe


if __name__ == "__main__":
    
    board = Board
    board.parse_instance()
    state = BimaruState(board)
    state.board.clear(state.board)
    state.horizontal_4(4,4)

    for i in range(10):
        print(state.board.config[i])
    
    #board.__str__(board)
    print()
    print("Rows list:    ", board.rows)
    print("Columns list: ", board.columns)
    print()
    print("Get value function: ", board.get_value(board, 1, 6))
    print("\nGet adjacent values:")
    print("Vertical: ", board.adjacent_vertical_values(board, 8, 5))
    print("Horizontal: ", board.adjacent_horizontal_values(board, 8, 9))



    # TODO:
    # Ler o ficheiro do standard input, **DONE**
    # Usar uma técnica de procura para resolver a instância,
    # Retirar a solução a partir do nó resultante,
    # Imprimir para o standard output no formato indicado.
    pass
