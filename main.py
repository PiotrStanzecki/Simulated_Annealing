#Deklaracja bibliotek
from tkinter import *
import numpy as np
import random as rand 

#Deklaracja stalych
CANV_WIDTH = 800
CANV_HEIGHT = 600
RADIUS = 3
PADDING = 70
SCALEX = 3
SCALEY = 8
KPARAM = 0.95
TPOCZ = 1000    
#NUMBER_POINTS = 131
NUM_ITER = 150000

#Funkcja pobierajaca punkty z pliku
def parse(inputfile):
    try:
        f = open(inputfile)
    except FileNotFoundError:
        print("Brak pliku")

    text = f.readline()
    x = []
    y = []
    tabl = []

    while text and text.strip() != 'EOF':
        tabl = text.split(' ')
    
        if len(tabl) > 2:
            tabl[2].strip()
            x.append(int(tabl[1]))
            y.append(int(tabl[2]))
        text = f.readline()

    f.close()
    return x, y

#Funkcja rysujaca punkty na canvasie z biblioteki tkinter
def drawPoints(x, y):
    canv.delete("all") 
    for i in range(0, len(x)):
        px = x[i] * SCALEX + PADDING
        py = y[i] * SCALEY + PADDING
        canv.create_oval(px - RADIUS, py + RADIUS, px + RADIUS, py - RADIUS, fill = 'red')

#Funkcja generujaca startowe polaczenia dla punktow
#0 -> 1 -> 2 .... -> len(x)-1 -> 0
def randConn(x, y):
    conn = []
    n = len(x)
    for i in range(n):
        conn.append((i, (i + 1) % n))
    return conn

#Funkcja rysujaca wszystkie polaczenia
def drawConn(x, y, conn):
    for (i, i_k) in conn:
    
        x1 = x[i] * SCALEX + PADDING
        y1 = y[i] * SCALEY + PADDING
        x2 = x[i_k] * SCALEX + PADDING
        y2 = y[i_k] * SCALEY + PADDING
        canv.create_line(x1, y1, x2, y2)

#Funkcja wyznaczajaca dystans pomiedzy dwoma punktami
def dist(x1, y1, x2, y2):
    return np.sqrt((x2 - x1)**2 + (y2 - y1)**2) 

#Funkcja wyliczajaca calkowita dlugosc trasy
def whole_dist(x, y, conn):
    distance = 0
    for (i, i_k) in conn:
        distance += dist(x[i], y[i], x[i_k], y[i_k])
    return distance

#Funkcja zmieniajaca temperature
def temp(T0):
    return T0 * (KPARAM)

#Funkcja akceptacji
def accFun(d_old, d_new, T):
    if T <= 0: return 0
    return np.exp((d_old - d_new) / T)

#Funkcja zamieniajaca pozycje dwoch punktow
def swap(x, y):
    
    nx = x[:] 
    ny = y[:]
    
    n = rand.randint(0, len(x) - 1)
    m = rand.randint(0, len(x) - 1)
    while m == n:
        m = rand.randint(0, len(x) - 1)
    
    
    nx[n], nx[m] = nx[m], nx[n]
    ny[n], ny[m] = ny[m], ny[n]

    return nx, ny

#Funkcja, w ktorej zachodzi caly algorytm
def simulate(x, y, conn, T):
    current_dist = whole_dist(x, y, conn)
    
    for i in range(0, NUM_ITER + 1):
        
        x_new, y_new = swap(x, y)
        new_dist = whole_dist(x_new, y_new, conn)

       
        if new_dist < current_dist:
            
            x, y = x_new, y_new
            current_dist = new_dist
        else:
            
            p = accFun(current_dist, new_dist, T)
            if p > rand.random():
                x, y = x_new, y_new
                current_dist = new_dist
        
        T = temp(T)

        
        if i % 50 == 0:
            drawPoints(x, y)
            drawConn(x, y, conn)
            canv.update() 
            print("Iteracja " + str(i) + " : " + str(whole_dist(x,y,conn)))

    
    drawPoints(x, y)
    drawConn(x, y, conn)
    return x, y

#Funkcja startujaca caly algorytm
def startSimul(x, y, conn):
    main.after(100, lambda: simulate(x, y, conn, TPOCZ))


#Deklaracja punktow
x, y = parse('test343.txt')

NUMBER_POINTS = len(x)

#Deklaracja polaczen poczatkowych
conn = randConn(x, y)

#Deklaracja canvas 
main = Tk()
main.title("Symulowane Wyżarzanie")
canv = Canvas(main, width = CANV_WIDTH, height = CANV_HEIGHT)
canv.pack(expand = YES, fill = BOTH)

#Rysowanie wstepne punktow i polaczen poczatkowych

drawPoints(x, y)
drawConn(x, y, conn)

print("Poczatkowa droga: ")
print(whole_dist(x,y,conn))

#Przypisanie lewemu przycisku myszy startu algorytmu
canv.bind('<Button-1>', lambda event: startSimul(x, y, conn))


#Deklaracje konfiguracyjne do stworzenia i uruchomienia okna
main.geometry("1200x600")
mainloop()