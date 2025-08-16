class Table:
    def __init__(self, n):
        self.size = n
        self.table = self.createTable()
    def createTable(self):
        Table = [['.'] * (self.size + 1) for i in range(self.size + 1)]
        for i in range(self.size + 1):
            for j in range(self.size + 1):
                if i == 0:
                    Table[i][j] = j
                elif j == 0:
                    Table[i][j] = i
        return Table



        
