#LINHA 96 E 212 DO SEARCH.PY
#BIMARU.PY -  209 e 411

#Falta perceber porque e que o gajo altera o mesmo estado com as actions todas, em vez de gerar nos filhos.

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
    
    def vertical_4(self, row, col):
            return BimaruState(self.board.insertBoat(row, col, 4, VERTICAL))

    def horizontal_4(self, row:int, col:int):
            return BimaruState(self.board.insertBoat(row, col, 4, HORIZONTAL))

    def vertical_3(self, row:int, col:int):
            return BimaruState(self.board.insertBoat(row, col, 3, VERTICAL)), 
     
    def horizontal_3(self, row:int, col:int):
            return BimaruState(self.board.insertBoat(row, col, 3, HORIZONTAL))
        
    def vertical_2(self, row:int, col:int):
            return BimaruState(self.board.insertBoat(row, col, 2, VERTICAL))
        
    def horizontal_2(self, row:int, col:int):
            return BimaruState(self.board.insertBoat(row, col, 2, HORIZONTAL))

    def insert_1(self, row:int, col:int):
        if (self.board.possible_coordenates(row, col, 1, VERTICAL)):
            return BimaruState(self.board.insertBoat(row, col, 1, VERTICAL))

    def water(self, row:int, col:int):
        return BimaruState(self.board.turn_into_water(row, col))
    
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
        self.boatsFour = 1
        self.boatsThree = 2
        self.boatsTwo = 3
        self.boatsOne = 4

    def get_value(self, row: int, col: int) -> str:
        """Devolve o valor na respetiva posição do tabuleiro."""
        if row > 9 or col > 9:
            return None
        else:
            return self.config[row][col]

    def adjacent_vertical_values(self, row: int, col: int) -> (str, str):       # Qnd sai fora dos limites, queres meter "Out of Bonds"? (De momento esta "None")
        """Devolve os valores imediatamente acima e abaixo,
        respectivamente.
        -> Tuplo = (acima, baixo)"""
        if LIM_MIN <= row <= LIM_MAX and LIM_MIN <= col <= LIM_MAX:
            if row == LIM_MIN:
                return (None, self.get_value(row+1,col))
            elif row == LIM_MAX:
                return (self.get_value(row-1,col), None)
            else:
                return (self.get_value(row-1,col), self.get_value(row+1,col))
        else:
            return Error

    def adjacent_horizontal_values(self, row: int, col: int) -> (str, str):       # Qnd sai fora dos limites, queres meter "Out of Bonds"? (De momento esta "None")
        """Devolve os valores imediatamente à esquerda e à direita,
        respectivamente.
        -> Tuplo = (esquerda, direita)"""
        if LIM_MIN <= row <= LIM_MAX and LIM_MIN <= col <= LIM_MAX:
            if col == LIM_MIN:
                return (None, self.get_value(row,col+1))
            elif col == LIM_MAX:
                return (self.get_value(row,col-1), None)
            else:
                return (self.get_value(row,col-1), self.get_value(row,col+1))
        else:
            return Error
        

    def __str__(self) -> str:
        for row in range (10):
            for col in range (10):
                if (self.get_value(row, col) == None):
                    print(".", end="")
                else:
                    print(self.get_value(row, col), end="")
            print("\n")


    def insertBoat(self, row:int, col:int, length:int, orientation:int):

        childBoard = self

        childBoard.decrease_n_of_boats(length)


        if orientation == VERTICAL:
            for i in range(length):
                if childBoard.config[row+i][col] == None:
                    if length == 1 and childBoard.config[row+i][col] != "C":
                        childBoard.config[row+i][col] = "c"
                        childBoard.decrease_value(row+i, col)

                    elif i == 0 and childBoard.config[row+i][col] != "T":
                        childBoard.config[row+i][col] = "t"
                        childBoard.decrease_value(row+i, col)
                    
                    elif i == length - 1 and childBoard.config[row+i][col] != "B":
                        childBoard.config[row+i][col] = "b"
                        childBoard.decrease_value(row+i, col)
                        
                    elif childBoard.config[row+i][col] != "M":
                        childBoard.config[row+i][col] = "m"
                        childBoard.decrease_value(row+i, col)

            
            for i in range(length):
                childBoard.clear_around(row+i, col, childBoard.config[row+i][col]) 
            

        if orientation == HORIZONTAL:
            for i in range(length):
                if childBoard.config[row][col+i] == None:
                    if i == 0:
                        childBoard.config[row][col+i] = "l"
                        childBoard.decrease_value(row, col+i)
                    elif i == length - 1:
                        childBoard.config[row][col+i] = "r"
                        childBoard.decrease_value(row, col+i)
                    else:
                        childBoard.config[row][col+i] = "m"
                        childBoard.decrease_value(row, col+i)
            
            for i in range(length):
                childBoard.clear_around(row, col+i, childBoard.config[row][col+i])

        for i in range(10):
                print(self.config[i])  

        print()
        #print("Rows list:    ", node.state.board.rows)
        #print("Columns list: ", node.state.board.columns)
        #print("Boats of 4: ", node.state.board.boatsFour, "Boats of 3: ", node.state.board.boatsThree, \
        #      "Boats of 2: ", node.state.board.boatsTwo, "Boats of 1: ", node.state.board.boatsOne)
        #print("\n")
        return childBoard 

    

    def clearRC(self, n:int, type:int):
        if type == ROW:
            for i in range(10):
                self.turn_into_water(n, i)
        elif type == COLUMN:
            for i in range(10):
                self.turn_into_water(i, n)
        else:
            raise NotImplementedError

    def decrease_value(self, row:int, col:int):
        self.rows[row] -= 1
        self.columns[col] -= 1
        self.verify_complete(row, ROW)
        self.verify_complete(col, COLUMN)

    def verify_complete(self, n:int, type:int):
        if (type == ROW and self.rows[n] == 0):
            self.rows[n] = COMPLETED
            self.clearRC(n, ROW)
        elif (type == COLUMN and self.columns[n] == 0):
            self.columns[n] = COMPLETED
            self.clearRC(n, COLUMN)

    def verify_n_of_boats(self, length:int):
        if length == 1 and self.boatsOne > 0:
            return True
        elif length == 2 and self.boatsTwo > 0:
            return True
        elif length == 3 and self.boatsThree > 0:
            return True
        elif length == 4 and self.boatsFour > 0:
            return True
        
        return False

    def decrease_n_of_boats(self, length:int):
        if length == 1:
            self.boatsOne -= 1
        elif length == 2:
            self.boatsTwo -= 1
        elif length == 3:
            self.boatsThree -= 1
        elif length == 4:
            self.boatsFour -= 1

    def clear_around(self, row:int, col:int, tile:str):
        if tile == "C" or tile == "c":
            for i in range(3):
                for j in range(3):
                    self.turn_into_water(row-1+i, col-1+j)

        elif tile == "T" or tile == "t":
            for i in range(2):
                for j in range(3):
                    self.turn_into_water(row-1+i, col-1+j)
        
        elif tile == "B" or tile == "b":
            for i in range(2):
                for j in range(3):
                    self.turn_into_water(row+i, col-1+j)

        elif tile == "L" or tile == "l":
            for i in range(3):
                for j in range(2):
                    self.turn_into_water(row-1+i, col-1+j)
        
        elif tile == "R" or tile == "r":
            for i in range(2):
                for j in range(3):
                    self.turn_into_water(row-1+i, col+j)
        elif tile == "M":
            self.clear_mid_tiles(row, col)


    def turn_into_water(self, row:int, col:int):

        childBoard = self

        if childBoard.possible_tile(row, col) and childBoard.get_value(row, col) == None:
            childBoard.config[row][col] = "."

        return childBoard
    

    def possible_tile(self, row:int, col:int):
        if LIM_MIN <= row <= LIM_MAX and LIM_MIN <= col <= LIM_MAX:
            return True
        return False


    def clear_mid_tiles(self, row:int, col:int):
        for i in (-1, 1):
            for j in (-1, 1):
                self.turn_into_water(row+i, col+j)

        if "." in self.adjacent_horizontal_values(row, col):
            for i in (-1, 1):
                self.turn_into_water(row, col+i)

        elif "." in self.adjacent_vertical_values(row, col):
            for i in (-1, 1):
                self.turn_into_water(row+i, col)

   
    def available_space(self, row, col, length, orientation):
        if orientation == HORIZONTAL:
            if self.rows[row] < length or self.rows[row] == COMPLETED:
                return False
            
            for i in range(length):
                if self.columns[col+i] in (0, COMPLETED):
                    return False
            

        elif orientation == VERTICAL:
            if self.columns[col] < length or self.columns[col] == COMPLETED:
                return False

            for i in range(length):
                if self.rows[row+i] in (0, COMPLETED):
                    return False
        return True


    def check_rest_of_boat(self ,row, col, length, orientation):
        if orientation == VERTICAL:
                
            for i in range(length):
                if i == length - 1  and self.get_value(row+i, col) != "B" and \
                    self.get_value(row+i, col) != None:
                    return False
                
                elif i == 0 and self.get_value(row+i, col) != "T" and \
                    self.get_value(row+i, col) != None:
                    return False
                
                elif i not in (0, length -1) and self.get_value(row+i, col) != "M" and self.get_value(row+i, col) != None:
                    return False
                
        elif orientation == HORIZONTAL:

            for i in range(length):
                if i == length - 1  and (self.get_value(row, col+i) != "R" and \
                    self.get_value(row, col+i) != None):
                    return False
                
                elif i == 0 and (self.get_value(row, col+i) != "L" and \
                    self.get_value(row, col+i) != None):
                    return False

                elif i not in (0, length -1) and self.get_value(row, col+i) != "M" and self.get_value(row, col+i) != None:
                    return False 
                
                
        return True
            

    def possible_coords(self, length):
        poss_coord = []
        for i in range(10):
            for j in range(10):

                if (self.get_value(i, j) == None or \
                 self.get_value(i, j) == "L" ) and \
                 j + length - 1 <= LIM_MAX and \
                 self.available_space(i, j, length, HORIZONTAL) and\
                 self.check_rest_of_boat(i, j, length, HORIZONTAL):
        
                    if length == 4:
                        poss_coord.append(("Horizontal_4", (i, j)))
                    elif length == 3:
                        poss_coord.append(("Horizontal_3", (i, j)))
                    elif length == 2:
                        poss_coord.append(("Horizontal_2", (i, j)))
                    elif length == 1:
                        poss_coord.append(("Circle", (i, j)))

                if (self.get_value(i, j) == None or \
                 self.get_value(i, j) == "T" ) and \
                 i + length - 1 <= LIM_MAX and \
                 self.available_space(i, j, length, VERTICAL) and\
                 self.check_rest_of_boat(i, j, length, VERTICAL):

                    if length == 4:
                        poss_coord.append(("Vertical_4", (i, j)))
                    elif length == 3:
                        poss_coord.append(("Verical_3", (i, j)))
                    elif length == 2:
                        poss_coord.append(("Vertical_2", (i, j)))
        print(poss_coord)
        return poss_coord
                


    @staticmethod
    def parse_instance():        
        """Lê o test do standard input (stdin) que é passado como argumento
        e retorna uma instância da classe Board.

        Por exemplo:
            $ python3 bimaru.py < input_T01

            > from sys import stdin
            > line = stdin.readline().split()
        """
        inputBoard = Board()

        inputBoard.rows = sys.stdin.readline().replace("\n", "").split("\t")
        inputBoard.rows.pop(0)
        inputBoard.rows = [eval(row) for row in inputBoard.rows]
        
        inputBoard.columns = sys.stdin.readline().replace("\n", "").split("\t")
        inputBoard.columns.pop(0)
        inputBoard.columns = [eval(row) for row in inputBoard.columns]
        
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
        
        for i in range(10):
            inputBoard.verify_complete(i, ROW)
            inputBoard.verify_complete(i, COLUMN)


        hints = []

        for i in range(max):
            hint = sys.stdin.readline().replace("\n", "").split("\t")
            hint.pop(0)
            hint[0] = int(hint[0])
            hint[1] = int(hint[1])
            hints.append((hint[0], hint[1], hint[2]))


            if (hint[2] != "W" ):
                inputBoard.decrease_value(hint[0], hint[1])
            inputBoard.config[hint[0]][hint[1]] = hint[2]
            if (hint[2] == "C"):
                inputBoard.decrease_n_of_boats(1)


        for h in hints:
            inputBoard.clear_around(h[0], h[1], h[2])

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

        if self.board.boatsFour > 0:
            return self.board.possible_coords(4)
        
        if self.board.boatsThree > 0:
            return self.board.possible_coords(3)
        
        if self.board.boatsTwo > 0:
            return self.board.possible_coords(2)
        
        if self.board.boatsOne > 0:
            return self.board.possible_coords(1)
        

        
        # TODO

    def result(self, state: BimaruState, action):
        """Retorna o estado resultante de executar a 'action' sobre
        'state' passado como argumento. A ação a executar deve ser uma
        das presentes na lista obtida pela execução de
        self.actions(state)."""

        

        if action[0] == "Horizontal_4":
            return state.horizontal_4(action[1][0], action[1][1])
        elif action[0] == "Vertical_4":
            return state.vertical_4(action[1][0], action[1][1])
        elif action[0] == "Horizontal_3":
            return state.horizontal_3(action[1][0], action[1][1])
        elif action[0] == "Vertical_3":
            return state.vertical_3(action[1][0], action[1][1])
        elif action[0] == "Horizontal_2":
            return state.horizontal_2(action[1][0], action[1][1])
        elif action[0] == "Vertical_2":
            return state.vertical_2(action[1][0], action[1][1])
        elif action[0] == "Circle":
            return state.insert_1(action[1][0], action[1][1])
        else:
            raise NotImplementedError()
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
    solution_node = breadth_first_tree_search(problem)
    solution_node.board.__str__(solution_node.board)


    '''
    board = Board.parse_instance()
    problem = Bimaru(board)


    for i in range(10):
        print(problem.initial.board.config[i])

    print()

    
    #board.__str__(board)
    print()
    print("Rows list:    ", problem.initial.board.rows)
    print("Columns list: ", problem.initial.board.columns, "\n")
    print("Boats of...(4, 3, 2, 1):  ", (problem.initial.board.boatsFour, problem.initial.board.boatsThree, problem.initial.board.boatsTwo, problem.initial.board.boatsOne))       
    print("\n")

    solution_node = depth_first_tree_search(problem)
    

    # TODO:
    # Ler o ficheiro do standard input, **DONE**
    # Usar uma técnica de procura para resolver a instância,
    # Retirar a solução a partir do nó resultante,
    # Imprimir para o standard output no formato indicado.
    pass
