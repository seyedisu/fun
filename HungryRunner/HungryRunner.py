import curses
import random
import time

# sett
PLA
stdscr = curses.initscr()
curses.noecho()
curses.cbreak()
stdscr.keypad(True)
curses.curs_set(False)
stdscr.nodelay(True)

# variables
PLAYER_CHAR = "X"
FOOD_COUNT = 30
FOOD_CHAR = "F"
ENEMY_COUNT = 4
ENEMY_CHAR = "E"
BLOCK_CHAR = "█"

maxline=curses.LINES - 1
maxcol=curses.COLS - 1

world = []
foods = []
enemys = []

# functions
def init():
    global player_l, player_c
    for i in range(maxline + 2):
        world.append([])
        for j in range(maxcol + 2):
            world[i].append(" " if random.random() > 0.03 else BLOCK_CHAR)
    for i in range(FOOD_COUNT):
        while True:
            l = random.randint(0, maxline)
            c = random.randint(0, maxcol)
            if world[l][c] != BLOCK_CHAR:
                foods.append((l, c, random.randint(5000, 10000)))
                break
    for i in range(ENEMY_COUNT):
        l = random.randint(0, maxline)
        c = random.randint(0, maxcol)
        if world[l][c] != BLOCK_CHAR:
            enemys.append((l, c))
    player_l = random.randint(0, maxline)
    player_c = random.randint(0, maxcol)

scor = 0
def draw():
    for i in range(maxline):
        for j in range(maxcol):
            stdscr.addch(i, j, world[i][j])
    stdscr.addch(player_l, player_c, PLAYER_CHAR)
    for i, j, k in foods:
        stdscr.addstr(i, j, FOOD_CHAR)
    for i, j in enemys:
        stdscr.addch(i, j, ENEMY_CHAR)
    stdscr.addstr(1, 1, f"scor: {scor}")
    stdscr.refresh()

def in_range(number, min, max):
    if number <= min:
        return min
    elif number >= max:
        return max
    else:
        return number

def mov(key):
    global player_l, player_c
    if key == "w" and world[player_l - 1][player_c] != BLOCK_CHAR:
        player_l -= 1
    elif key == "s" and world[player_l + 1][player_c] != BLOCK_CHAR:
            player_l += 1
    elif key == "a" and world[player_l][player_c - 1] != BLOCK_CHAR:
        player_c -= 1
    elif key == "d" and world[player_l][player_c + 1] != BLOCK_CHAR:
            player_c += 1 

    player_l = in_range(player_l, 0, maxline - 1)
    player_c = in_range(player_c, 0, maxcol - 1)

def eat():
    global scor, foods
    for i in range(len(foods)):
        if foods[i][2] != 0:
            if foods[i][0] == player_l and foods[i][1] == player_c:
                scor += 10
                while True:
                    l = random.randint(0, maxline)
                    c = random.randint(0, maxcol)
                    if world[l][c] != BLOCK_CHAR:
                        foods[i] = (l, c, random.randint(5000, 10000))
                        break

            else:
                foods[i] = (foods[i][0], foods[i][1], foods[i][2] - 1)
        else:
            while True:
                    l = random.randint(0, maxline)
                    c = random.randint(0, maxcol)
                    if world[l][c] != BLOCK_CHAR:
                        foods[i] = (l, c, random.randint(5000, 10000))
                        break

playing = True
def enemy():
    global enemys, playing
    for i in range(len(enemys)):
        if random.random() < 0.005:
            if enemys[i][0] < player_l:
                enemys[i] = (enemys[i][0] + 1, enemys[i][1])
        if random.random() < 0.005:
            if enemys[i][0] > player_l:
                enemys[i] = (enemys[i][0] - 1, enemys[i][1])
        if random.random() < 0.005:
            if enemys[i][1] < player_c:
                enemys[i] = (enemys[i][0], enemys[i][1] + 1)
        if random.random() < 0.005:
            if enemys[i][1] > player_c:
                enemys[i] = (enemys[i][0], enemys[i][1] - 1)
        
        if enemys[i][0] == player_l and enemys[i][1] == player_c:
            stdscr.addstr(maxline // 2, maxcol //2, "GAME OVER!")
            stdscr.refresh()
            time.sleep(3)
            playing = False

#program
init()
draw()

stdscr.addstr(maxline // 2, maxcol //2, "3")
stdscr.refresh()
time.sleep(1)
stdscr.addstr(maxline // 2, maxcol //2, "2")
stdscr.refresh()
time.sleep(1)
stdscr.addstr(maxline // 2, maxcol //2, "1")
stdscr.refresh()
time.sleep(1)
stdscr.addstr(maxline // 2, maxcol //2, "GO!")
stdscr.refresh()
time.sleep(1)

while playing:
    draw()
    try:
        key = stdscr.getkey()
    except:
        key = ""
    
    if key in "asdw":
        mov(key)
    elif key == "q":
        stdscr.addstr(maxline // 2, maxcol //2, "THANCK YOU FOR PLAYING :)")
        stdscr.refresh()
        time.sleep(3)
        break
    
    eat()
    enemy()

curses.nocbreak()
stdscr.keypad(False)
curses.echo()
curses.endwin()     stdscr.refresh()
        time.sleep(3)
        break
    
    eat()
    enemy()

curses.nocbreak()
stdscr.keypad(False)
curses.echo()
curses.endwin()     stdscr.refresh()
        time.sleep(3)
        break
    
    eat()
    enemy()

curses.nocbreak()
stdscr.keypad(False)
curses.echo()
curses.endwin()