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

"""
GUIDE:

1. Global Variables
2. BimaruState
3. Board
4. Bimaru(Problem)
5. Main

"""


#------- Global Variables -------#

LIM_MIN = 0
LIM_MAX = 9

COMPLETED = 11

HORIZONTAL = 0
VERTICAL = 1

ROW = 3
COLUMN = 4


#===================================#
#------------BIMARUSTATE------------#
#===================================#


class BimaruState:
    state_id = 0

    def __init__(self, board):
        self.board = board
        self.id = BimaruState.state_id
        BimaruState.state_id += 1

    def __lt__(self, other):
        return self.id < other.id
    
    def vertical_4(self, x, y):
        self.board.insertBoat(self.board, x, y, 4, VERTICAL)

    def horizontal_4(self, x:int, y:int):
        self.board.insertBoat(self.board, x, y, 4, HORIZONTAL)

    def vertical_3(self, x:int, y:int):
        self.board.insertBoat(self.board, x, y, 3, VERTICAL)
     
    def horizontal_3(self, x:int, y:int):
        self.board.insertBoat(self.board, x, y, 3, HORIZONTAL)
        
    def vertical_2(self, x:int, y:int):
        self.board.insertBoat(self.board, x, y, 2, VERTICAL)
        
    def horizontal_2(self, x:int, y:int):
        self.board.insertBoat(self.board, x, y, 2, HORIZONTAL)

    def insert_1(self, x:int, y:int):
        self.board.insertBoat(self.board, x, y, 1, VERTICAL)
    
    # TODO: outros metodos da classe


#=============================#
#------------BOARD------------#
#=============================#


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


    def insertBoat(self, x:int, y:int, length:int, orientation:int):
        if orientation == VERTICAL:
            for i in range(length):
                if self.config[x+i][y] == None:
                    if length == 1:
                        self.config[x+i][y] = "c"
                        self.decrease_value(self, x+i, y)

                    elif i == 0:
                        self.config[x+i][y] = "t"
                        self.decrease_value(self, x+i, y)
                    
                    elif i == length - 1:
                        self.config[x+i][y] = "b"
                        self.decrease_value(self, x+i, y)
                        
                    else:
                        self.config[x+i][y] = "m"
                        self.decrease_value(self, x+i, y)

            for i in range(length):
                self.clear_around(self, x+i, y, self.config[x+i][y]) 
            

        if orientation == HORIZONTAL:
            for i in range(length):
                if self.config[x][y+i] == None:
                    if i == 0:
                        self.config[x][y+i] = "l"
                        self.decrease_value(self, x, y+i)
                    elif i == length - 1:
                        self.config[x][y+i] = "r"
                        self.decrease_value(self, x, y+i)
                    else:
                        self.config[x][y+i] = "m"
                        self.decrease_value(self, x, y+i)
            
            self.clear_around(self, x, y, length, HORIZONTAL) 

    

    def clearRC(self, n:int, type:int):
        if type == ROW:
            for i in range(10):
                if (self.config[n][i] == None):
                    self.config[n][i] = "."
        elif type == COLUMN:
            for i in range(10):
                if (self.config[i][n] == None):
                    self.config[i][n] = "."
        else:
            raise NotImplementedError

    def decrease_value(self, x:int, y:int):
        self.rows[x] -= 1
        self.columns[y] -= 1
        self.verify_complete(self, x, ROW)
        self.verify_complete(self, y, COLUMN)

    def verify_complete(self, n:int, type:int):
        if (type == ROW and self.rows[n] == 0):
            self.rows[n] = COMPLETED
            self.clearRC(self, n, ROW)
        elif (type == COLUMN and self.columns[n] == 0):
            self.columns[n] = COMPLETED
            self.clearRC(self, n, COLUMN)



    def clear_around(self, x:int, y:int, tile:str):     # [(x, y, tile), (...), (...)]
        if tile == "C" or tile == "c":
            for i in range(3):
                for j in range(3):
                    self.turn_into_water(self, x-1+i, y-1+j)

        elif tile == "T" or tile == "t":
            for i in range(2):
                for j in range(3):
                    self.turn_into_water(self, x-1+i, y-1+j)
        
        elif tile == "B" or tile == "b":
            for i in range(2):
                for j in range(3):
                    self.turn_into_water(self, x+i, y-1+j)

        elif tile == "L" or tile == "l":
            for i in range(3):
                for j in range(2):
                    self.turn_into_water(self, x-1+i, y-1+j)
        
        elif tile == "R" or tile == "r":
            for i in range(2):
                for j in range(3):
                    self.turn_into_water(self, x-1+i, y+j)


#############################################################################
    def turn_into_water(self, x:int, y:int):
        if self.possible_tile(self, x, y) and self.get_value(self, x, y) == None:
            self.config[x][y] = "."
    
    def possible_tile(self, x:int, y:int):
        if LIM_MIN <= x <= LIM_MAX and LIM_MIN <= y <= LIM_MAX:
            return True
        return False
#############################################################################

    """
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

    """

    @staticmethod
    def parse_instance():        
        """Lê o test do standard input (stdin) que é passado como argumento
        e retorna uma instância da classe Board.

        Por exemplo:
            $ python3 bimaru.py < input_T01

            > from sys import stdin
            > line = stdin.readline().split()
        """
        inputBoard = Board

        inputBoard.rows = sys.stdin.readline().replace("\n", "").split("\t")
        inputBoard.rows.pop(0)
        inputBoard.rows = [eval(x) for x in inputBoard.rows]
        
        inputBoard.columns = sys.stdin.readline().replace("\n", "").split("\t")
        inputBoard.columns.pop(0)
        inputBoard.columns = [eval(x) for x in inputBoard.columns]
        
        max = int(sys.stdin.readline())

        inputBoard.config = [[None, None, None, None, None, None, None, None, None, None],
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
            hint[1] = int(hint[1])
            hint[2] = int(hint[2])
            if (hint[3] != "W" ):
                inputBoard.rows[hint[1]] -= 1
                inputBoard.columns[hint[2]] -= 1
            inputBoard.config[hint[1]][hint[2]] = hint[3]
            inputBoard.clear_around(inputBoard, hint[1], hint[2], hint[3])

        for i in range(10):
            inputBoard.verify_complete(inputBoard, i, ROW)
        for j in range(10):
            inputBoard.verify_complete(inputBoard, j, COLUMN)
        
        return inputBoard      



    # TODO: outros metodos da classe

#=======================================#
#------------BIMARU(PROBLEM)------------#
#=======================================#

class Bimaru(Problem):
    def __init__(self, board: Board):
        """O construtor especifica o estado inicial."""
        self.initial = BimaruState(board)
        self.board = board        
        # TODO

    def actions(self, state: BimaruState):
        """Retorna uma lista de ações que podem ser executadas a
        partir do estado passado como argumento."""
        return ["horizontal_four", "vertical_four", "horizontal_three", "vertical_three", "horizontal_two", "vertical_two", "circle"]
        # TODO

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
        elif action == "circle":
            return state.insert_1()
        # TODO

    def goal_test(self, state: BimaruState):
        """Retorna True se e só se o estado passado como argumento é
        um estado objetivo. Deve verificar se todas as posições do tabuleiro
        estão preenchidas de acordo com as regras do problema."""
        for i in range(10):
            if state.board.rows[i] != COMPLETED or state.board.columns[i] != COMPLETED:
                return False
        return True

        # TODO

    def h(self, node: Node):
        """Função heuristica utilizada para a procura A*."""
        # TODO
        pass

    # TODO: outros metodos da classe


#============================#
#------------MAIN------------#
#============================#


if __name__ == "__main__":

    '''
 
    board = Board
    board.parse_instance()

    for i in range(10):
        print(board.config[i])

    print()
    print("Rows list:    ", board.rows)
    print("Columns list: ", board.columns)
    print()
    print("Get value function: ", board.get_value(board, 1, 6))
    print("\nGet adjacent values:")
    print("Vertical: ", board.adjacent_vertical_values(board, 8, 5))
    print("Horizontal: ", board.adjacent_horizontal_values(board, 8, 9))

    

    problem = Bimaru(board)


    solution_node = breadth_first_tree_search(problem)~

    

    solution_node.board.__str__(solution_node.board)


    '''
    board = Board
    board.parse_instance()
    state = BimaruState(board)
    state.vertical_4(0,0)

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
