# bimaru.py: Template para implementação do projeto de Inteligência Artificial 2022/2023.
# Devem alterar as classes e funções neste ficheiro de acordo com as instruções do enunciado.
# Além das funções e classes já definidas, podem acrescentar outras que considerem pertinentes.

# Grupo 79:
# 103425 Tomás Cruz
# 103471 João Fidalgo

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
    iterative_deepening_search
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
    
    def vertical_4(self, row:int, col:int):
        return BimaruState(self.board.insertBoat(row, col, 4, VERTICAL))

    def horizontal_4(self, row:int, col:int):
        return BimaruState(self.board.insertBoat(row, col, 4, HORIZONTAL))

    def vertical_3(self, row:int, col:int):
        return BimaruState(self.board.insertBoat(row, col, 3, VERTICAL)) 
     
    def horizontal_3(self, row:int, col:int):
        return BimaruState(self.board.insertBoat(row, col, 3, HORIZONTAL))
        
    def vertical_2(self, row:int, col:int):
        return BimaruState(self.board.insertBoat(row, col, 2, VERTICAL))
        
    def horizontal_2(self, row:int, col:int):
        return BimaruState(self.board.insertBoat(row, col, 2, HORIZONTAL))

    def insert_1(self, row:int, col:int):
        return BimaruState(self.board.insertBoat(row, col, 1, VERTICAL))

    def water(self, row:int, col:int):
        return BimaruState(self.board.turn_into_water(row, col))
    
    # TODO: outros metodos da classe


#=============================#
#------------BOARD------------#
#=============================#


class Board:
    """Representação interna de um tabuleiro de Bimaru."""

    def __init__(self, n_boats_rows, n_pieces_cols, config, boatsFour, boatsThree, boatsTwo, boatsOne) -> None:
        self.n_boats_rows = n_boats_rows.copy()
        self.n_pieces_cols = n_pieces_cols.copy()
        self.config = config.copy()
        self.boatsFour = boatsFour
        self.boatsThree = boatsThree
        self.boatsTwo = boatsTwo
        self.boatsOne = boatsOne

    def get_value(self, row: int, col: int) -> str:
        """Devolve o valor na respetiva posição do tabuleiro."""
        if row > 9 or col > 9:
            return None
        else:
            return self.config[row][col]

    def adjacent_vertical_values(self, row: int, col: int) -> (str, str):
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

    def adjacent_horizontal_values(self, row: int, col: int) -> (str, str):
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
            print()


    def insertBoat(self, row:int, col:int, length:int, orientation:int):
        '''Inserts a boat with the given orientation (Vertical/Horizontal) and
        length, in the row and columns also given in the arguments.'''
        child_config = self.config.copy()
        child_boatsFour = self.boatsFour
        child_boatsThree = self.boatsThree
        child_boatsTwo = self.boatsTwo
        child_boatsOne = self.boatsOne
        child_n_boats_rows = self.n_boats_rows
        child_n_pieces_cols = self.n_pieces_cols

        childBoard = Board(child_n_boats_rows, child_n_pieces_cols, child_config, child_boatsFour, child_boatsThree, child_boatsTwo, child_boatsOne)

        childBoard.decrease_n_of_boats(length)

        if orientation == VERTICAL:
            for i in range(length):
                if length == 1 and childBoard.get_value(row+i, col) != "C":
                    childBoard.config[row+i][col] = "c"
                else:
                    if i == 0 and childBoard.get_value(row+i, col) != "T":
                        childBoard.config[row+i][col] = "t"
                    elif i == length - 1 and childBoard.get_value(row+i, col) != "B":
                        childBoard.config[row+i][col] = "b"
                    elif i not in (0, length-1) and childBoard.get_value(row+i, col) != "M":
                        childBoard.config[row+i][col] = "m"
            
                if childBoard.get_value(row+i, col).islower():
                    childBoard.decrease_value(row+i, col)
                    
                childBoard.clear_around(row+i, col, childBoard.config[row+i][col])            

        if orientation == HORIZONTAL:
            for i in range(length):
                if i == 0 and childBoard.get_value(row, col+i) != "L":
                    childBoard.config[row][col+i] = "l"
                elif i == length-1 and childBoard.get_value(row, col+i) != "R":
                    childBoard.config[row][col+i] = "r"
                elif i not in (0, length-1) and childBoard.get_value(row, col+i) != "M":
                    childBoard.config[row][col+i] = "m"
                    
                if childBoard.get_value(row, col+i).islower():
                    childBoard.decrease_value(row, col+i)

                childBoard.clear_around(row, col+i, childBoard.config[row][col+i])

        return childBoard 


    def clearRC(self, n:int, type:int):
        '''Fills the empty spaces of the given row/column (n) with water.'''
        if type == ROW:
            for i in range(10):
                self.turn_into_water(n, i)
        elif type == COLUMN:
            for i in range(10):
                self.turn_into_water(i, n)

    def decrease_value(self, row:int, col:int):
        '''Decreases the value of the number of boat pieces left to put in the
        given row and col.'''
        self.n_boats_rows[row] -= 1
        self.n_pieces_cols[col] -= 1
        self.verify_complete(row, ROW)
        self.verify_complete(col, COLUMN)

    def verify_complete(self, n:int, type:int):
        '''Verifies if the given row/column (n) is complete, i.e, if the number
        of pieces left to place on the board is equal to 0, filling the same
        row/column with water in it's empty spaces.'''
        if (type == ROW and self.n_boats_rows[n] == 0):
            self.n_boats_rows[n] = COMPLETED
            self.clearRC(n, ROW)
        elif (type == COLUMN and self.n_pieces_cols[n] == 0):
            self.n_pieces_cols[n] = COMPLETED
            self.clearRC(n, COLUMN)

    def verify_n_of_boats(self, length:int):
        '''Checks if the there are still boats left to place on the board'''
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
        '''Decreases the number of boats of a specific length left to place on
        the board'''
        if length == 1:
            self.boatsOne -= 1
        elif length == 2:
            self.boatsTwo -= 1
        elif length == 3:
            self.boatsThree -= 1
        elif length == 4:
            self.boatsFour -= 1

    def clear_around(self, row:int, col:int, piece:str):
        '''Fills the surroundings of a boat piece in the given coordenates,
        depending on its type.'''
        if piece == "C" or piece == "c":
            for i in range(3):
                for j in range(3):
                    self.turn_into_water(row-1+i, col-1+j)

        elif piece == "T" or piece == "t":
            for i in range(3):
                for j in range(3):
                    if i == 2 and j == 1:
                        continue
                    self.turn_into_water(row-1+i, col-1+j)
        
        elif piece == "B" or piece == "b":
            for i in range(3):
                for j in range(3):
                    if i == 0 and j == 1:
                        continue
                    self.turn_into_water(row-1+i, col-1+j)

        elif piece == "L" or piece == "l":
            for i in range(3):
                for j in range(3):
                    if i == 1 and j == 2:
                        continue
                    self.turn_into_water(row-1+i, col-1+j)
        elif piece == "R" or piece == "r":
            for i in range(3):
                for j in range(3):
                    if i == 1 and j == 0:
                        continue
                    self.turn_into_water(row-1+i, col-1+j)
        elif piece == "M" or piece == "m":
            self.clear_mid_pieces(row, col)


    def turn_into_water(self, row:int, col:int):
        '''If the given coordenates are valid and their value is None, i.e.,
        is an empty space, fills it with water.'''

        if self.possible_piece(row, col) and self.get_value(row, col) == None:
            self.config[row][col] = "."

        return
    

    def possible_piece(self, row:int, col:int):
        '''Checks if the given coordenates are within the board's limits.'''
        if LIM_MIN <= row <= LIM_MAX and LIM_MIN <= col <= LIM_MAX:
            return True
        return False


    def clear_mid_pieces(self, row:int, col:int):
        '''Auxiliar function to fill the surroundings of a "middle" piece'''
        for i in (-1, 1):
            for j in (-1, 1):
                self.turn_into_water(row+i, col+j)

        if "." in self.adjacent_horizontal_values(row, col):
            for i in (-1, 1):
                self.turn_into_water(row, col+i)

        elif "." in self.adjacent_vertical_values(row, col):
            for i in (-1, 1):
                self.turn_into_water(row+i, col)

   
    def available_space(self, row, col, length, n_missing_pieces, orientation):
        '''Checks if there is enough space to place a boat in the given
        coordenates.'''
        if orientation == HORIZONTAL:
            if self.n_boats_rows[row] < n_missing_pieces:
                return False
            
            for i in range(length):
                if self.get_value(row, col+i) == None and self.n_pieces_cols[col+i] in (0, COMPLETED):
                    return False
            

        elif orientation == VERTICAL:
            if self.n_pieces_cols[col] < n_missing_pieces:
                return False
            
            for i in range(length):
                if self.get_value(row+i, col) == None and self.n_boats_rows[row+i] in (0, COMPLETED):
                    return False
        return True


    def check_rest_of_boat(self ,row, col, length, orientation):
        '''Checks if the rest of the boat's information is valid to place
        it in the given coordenates'''
        n_missing_pieces = length
        priority = False

        if orientation == VERTICAL:
                
            for i in range(length):
                if self.get_value(row+i, col) != None and self.get_value(row+i, col).isupper():
                    priority = True
                    n_missing_pieces -= 1

                if i == length - 1  and self.get_value(row+i, col) != "B" and \
                    self.get_value(row+i, col) != None:
                    return (False, False)
                elif i == 0 and self.get_value(row+i, col) != "T" and \
                    self.get_value(row+i, col) != None:
                    return (False, False)
                elif i not in (0, length -1) and self.get_value(row+i, col) != "M" and self.get_value(row+i, col) != None:
                    return (False, False)
                
        elif orientation == HORIZONTAL:

            for i in range(length):
                if self.get_value(row, col+i) != None and self.get_value(row, col+i).isupper():
                    priority = True
                    n_missing_pieces -= 1

                if i == length - 1  and (self.get_value(row, col+i) != "R" and \
                    self.get_value(row, col+i) != None):
                    return (False, False)
                elif i == 0 and (self.get_value(row, col+i) != "L" and \
                    self.get_value(row, col+i) != None):
                    return (False, False)
                elif i not in (0, length -1) and self.get_value(row, col+i) != "M" and self.get_value(row, col+i) != None:
                    return (False, False) 
                            
        return (self.available_space(row, col, length, n_missing_pieces, orientation), priority)
            

    def valid_board(self):
        '''Checks id the board is comparing the ramain number of pieces
        left to place in each row with the number of empty spaces in the same
        row, i.e., if there are less empty spaces than the number of pieces to
        place in the same row, it's automatically impossible to fulfill the
        objective.'''
        empty_spaces = 0
        for i in range(10):
            for j in range(10):
                if self.get_value(i, j) == None:
                    empty_spaces += 1
            if self.n_boats_rows[i] != COMPLETED and self.n_boats_rows[i] > empty_spaces:
                return False 
            empty_spaces = 0

        return True

    def possible_coords(self, length):
        poss_coord = []

        if not self.valid_board():
            return []
        
        for i in range(10):
            for j in range(10):

                if (self.get_value(i, j) == None or \
                 self.get_value(i, j) == "L" ) and \
                 j + length - 1 <= LIM_MAX:
                 
                    possible_and_priority = self.check_rest_of_boat(i, j, length, HORIZONTAL)
                    if possible_and_priority[0]:
        
                        if length == 4:
                            if possible_and_priority[1]:
                                poss_coord.append(("Horizontal_4", (i, j)))
                            else:
                                poss_coord.insert(0, ("Horizontal_4", (i, j)))
                        elif length == 3:
                            if possible_and_priority[1]:
                                poss_coord.append(("Horizontal_3", (i, j)))
                            else:
                                poss_coord.insert(0, ("Horizontal_3", (i, j)))
                        elif length == 2:
                            if possible_and_priority[1]:
                                poss_coord.append(("Horizontal_2", (i, j)))
                            else:
                                poss_coord.insert(0, ("Horizontal_2", (i, j)))
                        elif length == 1:
                            poss_coord.append(("Circle", (i, j)))

                if (self.get_value(i, j) == None or \
                 self.get_value(i, j) == "T" ) and \
                 i + length - 1 <= LIM_MAX:

                    possible_and_priority = self.check_rest_of_boat(i, j, length, VERTICAL)
                    if possible_and_priority[0]:
        
                        if length == 4:
                            if possible_and_priority[1]:
                                poss_coord.append(("Vertical_4", (i, j)))
                            else:
                                poss_coord.insert(0, ("Vertical_4", (i, j)))
                        elif length == 3:
                            if possible_and_priority[1]:
                                poss_coord.append(("Vertical_3", (i, j)))
                            else:
                                poss_coord.insert(0, ("Vertical_3", (i, j)))
                        elif length == 2:
                            if possible_and_priority[1]:
                                poss_coord.append(("Vertical_2", (i, j)))
                            else:
                                poss_coord.insert(0, ("Vertical_2", (i, j)))

        return poss_coord

    def empty_spaces(self):
        '''Gives the value for the heurisitica function which is the number of
        pieces left to place on the board'''
        empty_spaces = 0
        for i in range(10):
            if self.n_boats_rows[i] != COMPLETED:
                empty_spaces += self.n_boats_rows[i]
        return empty_spaces


    @staticmethod
    def parse_instance():        
        """Lê o test do standard input (stdin) que é passado como argumento
        e retorna uma instância da classe Board.

        Por exemplo:
            $ python3 bimaru.py < input_T01

            > from sys import stdin
            > line = stdin.readline().split()
        """
        

        n_boats_rows = sys.stdin.readline().replace("\n", "").split("\t")
        n_boats_rows.pop(0)
        n_boats_rows = np.array([eval(row) for row in n_boats_rows])
        
        n_pieces_cols = sys.stdin.readline().replace("\n", "").split("\t")
        n_pieces_cols.pop(0)
        n_pieces_cols = np.array([eval(row) for row in n_pieces_cols])
        
        max = int(sys.stdin.readline())

        config = np.array([[None for x in range(10)] for y in range(10)])
        
        inputBoard = Board(n_boats_rows, n_pieces_cols, config, 1, 2 ,3, 4)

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



            inputBoard.config[hint[0]][hint[1]] = hint[2]

            if hint[2] == "B" or hint[2] == "T" or hint[2] == "M" or hint[2] == "L" or hint[2] == "R":
                inputBoard.decrease_value(hint[0], hint[1]) 

            if hint[2] == "C":
                inputBoard.decrease_value(hint[0], hint[1])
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
        if state.board.boatsFour > 0:
            return state.board.possible_coords(4)
        if state.board.boatsThree > 0:
            return state.board.possible_coords(3)
        if state.board.boatsTwo > 0:
            return state.board.possible_coords(2)
        if state.board.boatsOne > 0:
            return state.board.possible_coords(1)
        return []
        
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
            if state.board.n_boats_rows[i] != COMPLETED or state.board.n_pieces_cols[i] != COMPLETED or \
                state.board.boatsFour != 0 or state.board.boatsThree != 0 or \
                state.board.boatsTwo != 0 or state.board.boatsOne != 0:
                return False
        return True

        # TODO

    def h(self, node: Node):
        """Função heuristica utilizada para a procura RBFS."""
        return node.state.board.empty_spaces()
        # TODO
        pass


 

    # TODO: outros metodos da classe


#============================#
#------------MAIN------------#
#============================#


if __name__ == "__main__":

    board = Board.parse_instance()
    problem = Bimaru(board)
    solution_node = recursive_best_first_search(problem, problem.h)
    solution_node.state.board.__str__()
    

    # TODO:
    # Ler o ficheiro do standard input, **DONE**
    # Usar uma técnica de procura para resolver a instância,
    # Retirar a solução a partir do nó resultante,
    # Imprimir para o standard output no formato indicado.
    pass