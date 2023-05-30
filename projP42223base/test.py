i = 10
for i in range (lasa20):
    print(i)

    '''def next_coordenates(self, last_coord):
        if last_coord == (-1, -1):
            return (0,0)
        next_row = last_coord[0]
        next_col = last_coord[1]
        next_col += 1
        if next_col > LIM_MAX:
            next_col = 0
            next_row += 1
        return (next_row, next_col)'''


    ''' def get_coordenates(self, last_coord) -> (int, int):
        next_coord = self.next_coordenates(last_coord)
        for i in range(next_coord[0], 10):
            for j in range(next_coord[1], 10):
                if self.get_value(i, j) == None or \
                    self.get_value(i, j) == "T" or \
                    self.get_value(i, j) == "L":
                    return (i, j)
                    
        return (COMPLETED, COMPLETED)'''




    '''if not self.possible_tile(row, col):
            return False
        print("(1) orientation, rows, col: ", orientation, " | ",row, col)
        if orientation == HORIZONTAL:
            
            if self.rows[row] < length or self.rows[row] == 11:
                return False
                
            for i in range(length):
                if self.possible_tile(row, col+i):
                    
                    if(self.columns[col+i] in (0, 11) or self.get_value(row, col+i) == "." or self.get_value(row, col+i) == "T"):
                        return False
                else:
                    return False
                    
        elif orientation == VERTICAL:
            print("(2) cols, length: ", self.columns[col], length)

            if self.columns[col] < length or self.columns[col] == 11:
                return False
            
            for i in range(length):
                if self.possible_tile(row+i, col):
                    if((self.rows[row+i] in (0, 11) or self.get_value(row+i, col) == "." or self.get_value(row, col+i) == "L")):
                        return False
                else:
                    return False
        
        return True'''
        