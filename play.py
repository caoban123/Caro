import chess
import numpy as np

class System():
    def __init__(self, n):
        self.table = chess.Table(n).table
        self.symbol1 = 'o'
        self.symbol2 = 'x'
    def check_rows(self, player):
        n = len(self.table)
        symbol = self.symbol1 if player == '1' else self.symbol2
        for row in self.table:
            cnt = 0
            if symbol in row:
                col = 0
                while col < n:
                    while col < n and row[col] == symbol:
                        cnt += 1
                        col += 1
                    if cnt == 5:
                        return True
                    col += 1
        return False
    def check_cols(self, player):
        symbol = self.symbol1 if player == '1' else self.symbol2
        table_trans = np.array(self.table).T
        n = len(table_trans)
        for row in table_trans:
            cnt = 0
            if symbol in row:
                col = 0
                while col < n:
                    while col < n and row[col] == symbol:
                        cnt += 1
                        col += 1
                    if cnt == 5:
                        return True
                    col += 1
        return False
    def check_main_diagonal(self, player):
        n = len(self.table)
        visited = [[0] * n for i in range(n)]
        symbol = self.symbol1 if player == '1' else self.symbol2
        cnt = 0
        for row in range(len(self.table)):
            if symbol in self.table[row]:
                for col in range(len(self.table)):
                    i, j = row, col
                    if self.table[i][j] == symbol and not visited[i][j]:
                        cnt = 0
                        while i < n and j < n and self.table[i][j] == symbol and not visited[i][j]:
                            visited[i][j] = 1
                            cnt += 1
                            i += 1
                            j += 1
                        if cnt == 5:
                            return True
        return False
    def check_minor_diagonal(self, player):
        n = len(self.table)
        visited = [[0] * n for i in range(n)]
        symbol = self.symbol1 if player == '1' else self.symbol2
        for row in range(len(self.table)-1, -1, -1):
            if symbol in self.table[row]:
                for col in range(len(self.table)-1, -1, -1):
                    i, j = row, col
                    if self.table[i][j] == symbol and not visited[i][j]:
                        cnt = 0
                        while i >= 0 and j >= 0 and self.table[i][j] == symbol and not visited[i][j]:
                            visited[i][j] = 1
                            cnt += 1
                            i -= 1
                            j += 1
                        if cnt == 5:
                            return True
        return False
    def fill_symbol(self, i, j, player):
        symbol = self.symbol1 if player == '1' else self.symbol2
        self.table[i][j] = symbol
    def display(self):
        n = len(self.table)
        print("    ", end="")
        for j in range(1, n):
            print(f"{j:>2}", end=" ")
        print("\n  +" + "---"*(n-1) + "+")
        
        for i in range(1, n):
            print(f"{i:>2}|", end="")
            for j in range(1, n):
                print(f"{self.table[i][j]:>2}", end=" ")
            print("|")
            
        print("  +" + "---"*(n-1) + "+")
    def start(self):
        n = len(self.table)
        visited = [[0] * n for i in range(n)]
        Player_1 = 1
        error_msg = ""  
        while True:
            self.display()
            if error_msg:
                print(error_msg) 
                error_msg = ""   
            try:
                i, j = map(int, input(f"Hãy nhập tọa độ cho người chơi {'1' if Player_1 else '2'}: ").split())
            except ValueError:
                error_msg = "Bạn phải nhập hai số nguyên cách nhau bởi dấu cách!"
                continue
            if not (0 <= i < n and 0 <= j < n):
                error_msg = "Tọa độ ngoài phạm vi bàn!"
                continue
            if visited[i][j]:
                error_msg = "Đã trùng tọa độ đã nhập"
                continue

            visited[i][j] = 1
            if Player_1:
                self.fill_symbol(i, j, '1')
                if self.check_cols('1') or self.check_main_diagonal('1') or self.check_rows('1') or self.check_minor_diagonal('1'):
                    self.display()
                    print('Người chơi 1 đã thắng')
                    return
                Player_1 = 0
            else:
                self.fill_symbol(i, j, '2')
                if self.check_cols('2') or self.check_main_diagonal('2') or self.check_rows('2') or self.check_minor_diagonal('2'):
                    self.display()
                    print('Người chơi 2 đã thắng')
                    return
                Player_1 = 1




if __name__ == "__main__":
    while True:
        try:
            n = int(input('Hãy nhập kích cỡ bàn: '))
            break
        except ValueError:
            print("Bạn phải nhập một số nguyên hợp lệ!")
    Game = System(n)
    Game.start()




