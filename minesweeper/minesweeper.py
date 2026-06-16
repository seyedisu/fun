class Table():
    def __init__(self, x, y):
        self.table = [["_" for i in range(x)] for j in range(y)]
    def show(self):
        from os import system
        system("cls")
        for i in range(len(self.table[0])):
            print(".", end="  ")
        print(".", end="    ")
        print("")
        for i in self.table:
            print(".", end=" ")
            for j in i:
                if type(j) == Bomb or type(j) == Flag:
                    print(j.char, end=" ")
                else:
                    print(j, end="  ")
            print("\n")
    def replace(self, x, y, char):
        self.table[y - 1][x - 1] = char
    
    def return_sell(self, x, y):
        return self.table[y - 1][x - 1]
    def show_with_replace(self, dic):
        for i in dic.keys():
            self.table[int(i.split()[1]) - 1][int(i.split()[0]) - 1] = dic[i]
        self.show()

class Bomb:
    def __init__(self, char):
        self.char = char

class Flag:
    def __init__(self, char):
        self.char = char

def around(table, x, y):
    pass

def game(x, y, total_of_bomb):
    table = Table(x, y)
    bomb = Bomb("💣")
    flag = Flag("🏴")
    bomb_list = []
    flag_list = []
    numbers_dic = {}
    
                    
    from random import randint

    for i in range(total_of_bomb):
        while True:
            a, b = randint(1, x), randint(1, y)
            if (a, b) in bomb_list:
                continue
            else:
                bomb_list.append((a, b))
                break
    
    for j in range(y):
        for i in range(x):
            move_list = [(-1, -1), (0, -1), (1, -1),
                             (-1, 0),           (1, 0),
                             (-1, 1), (0, 1), (1, 1)]
            tab = 0
            for a, b in move_list:
                if (i + 1 + a, j + 1 + b) in bomb_list:
                    tab += 1
            numbers_dic[f"{i + 1} {j + 1}"] = tab
                    
    while True:
        table.show()
        t = 0
        for i in flag_list:
            if i in bomb_list:
                t += 1
        if t == len(bomb_list):
            true_flag = Flag("🚩")
            true_list = []
            for x in flag_list:
                if x in bomb_list:
                    flag_list.remove(x)
                    bomb_list.remove(x)
                    true_list.append(x)
            for a, b in flag_list:
                table.replace(a, b, flag)
            for a, b in true_list:
                table.replace(a, b, true_flag)
            for a, b in bomb_list:
                table.replace(a, b, bomb)
            table.show()
            print("WIN! :)")
            break
        inp = input().split(" ")
        if inp[0] == "flag":
            table.replace(int(inp[1]), int(inp[2]), flag)
            flag_list.append((int(inp[1]), int(inp[2])))
            continue
        else:
            i = int(inp[0])
            j = int(inp[1])
            
            if (i, j) in bomb_list:
                true_flag = Flag("🚩")
                true_list = []
                for x in flag_list:
                    if x in bomb_list:
                        flag_list.remove(x)
                        bomb_list.remove(x)
                        true_list.append(x)
                for a, b in flag_list:
                    table.replace(a, b, flag)
                for a, b in true_list:
                    table.replace(a, b, true_flag)
                for a, b in bomb_list:
                    table.replace(a, b, bomb)
                table.show()
                print("game over :)")
                break
            else:
                def check_around(table, x, y):
                    move_list = [(-1, -1), (0, -1), (1, -1),
                                 (-1, 0),           (1, 0),
                                 (-1, 1), (0, 1), (1, 1)]
                    for a, b in move_list:

                        nx = x + a
                        ny = y + b
                        try:               
                            if 1 <= nx <= len(table.table[0]) and 1 <= ny <= len(table.table):
                                if table.return_sell(nx, ny) == "_":
                                 
                                    if numbers_dic[f"{nx} {ny}"] == 0:
                                        table.replace(nx, ny, " ")
                                        check_around(table, nx, ny)
                                    else:
                                        table.replace(nx, ny, numbers_dic[f"{nx} {ny}"])
                        except:
                            pass
                        
                move_list = [(-1, -1), (0, -1), (1, -1),
                                 (-1, 0),           (1, 0),
                                 (-1, 1), (0, 1), (1, 1)]
                if numbers_dic[f"{i} {j}"] == 0:
                    table.replace(i, j, " ")
                    check_around(table, i, j)
                else:
                    table.replace(i, j, numbers_dic[f"{i} {j}"])
    

                
                
                
                

game(10, 10, 15)
