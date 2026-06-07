import sys
import time
import numpy as np
from random import randrange
from tkinter import *
import tkinter as tk



def an_aus():
	global an
	global pos_1, pos_2
	if an == 1: an = 0
	elif an == 0:
		an = 1
		pos_1 = -10
		pos_2 = -10
		starten()
		
		
def starten():
	def starte():
		global gen1
		global gen2
		global gen_zaehler
		global an
		global regler
		w.delete(ALL)
		gen_zaehler += 1
		""" Checks the state of every cell (dead/alive)  """
		for i in range(rows):
			for j in range(cols):
				torus_zellenzustand(i,j)
		gen1 = np.array(gen2)
		feld_ausgabe()
		label.config(text="Generation: " + str(gen_zaehler))
		if an == 1: w.after(regler.get(), starte)
	starte()


""" checks if the neighbour is outside of the field """
def torus_koordinaten(pos, groesse):
	if pos == -1: return groesse - 1
	if pos == groesse: return 0
	else: return pos


def torus_zellenzustand(zellen_i, zellen_j):
	global gen1
	global gen2
	lebende_nachbarn = 0
	beginn1 = zellen_i - 1
	beginn2 = zellen_j - 1
	ende1 = zellen_i + 2
	ende2 = zellen_j + 2
	
	""" checks the neighbour cells  """
	for y in range(beginn1, ende1):
		for x in range(beginn2, ende2):
			if y == zellen_i and x == zellen_j: continue			
			y = torus_koordinaten(y,cols)
			x = torus_koordinaten(x,rows)
			if gen1[y][x] == 1: lebende_nachbarn += 1
	
	if lebende_nachbarn == 3 and gen1[zellen_i][zellen_j] == 0:
		gen2[zellen_i][zellen_j] = 1
	if lebende_nachbarn < 2 and gen1[zellen_i][zellen_j] == 1:
		gen2[zellen_i][zellen_j] = 0
	if lebende_nachbarn > 3 and gen1[zellen_i][zellen_j] == 1:
		gen2[zellen_i][zellen_j] = 0


def feld_ausgabe_und_konsole():
	global gen1
	global gen2	
	if rows > 10: print("  ", end = " ")
	else: print(" ", end = " ")
	for zahl in range(rows):
		print(zahl, end = " ")
	print("")
	print("_____________________________")
	
	for i in range(rows):
		if rows > 10 and i < 10: print(i, end = " |")
		else: print(i, end = "|")
		for j in range(cols):
			if gen1[i][j] == 1: 
				print("#", end = " ")
				w.create_rectangle(box * j, box * i, box + (box * j), box + (box * i), fill="green")
			else: 
				print(".", end = " ")
				w.create_rectangle(box * j, box * i, box + (box * j), box + (box * i), fill="red")
		print("")
	print("")



zaehlen = 0
id_kaestchen = -1

""" Objects that you can add on the field, with der cells/coordinates """
muster_liste = [["Cell", [[0,0]]], 
				["Glider", [ [-1,0], [0,1], [1,-1], [1,0], [1,1] ] ],
				["Blinker", [ [0,-1], [0,0], [0, 1] ] ],
				["Spaceship", [ [-2,-1], [-2,0], [-2,1], [-2,2], [-1,-2], [-1,2], [0,2], [1,-2], [1,1] ] ],
				["Tripole", [[-2,-2], [-2,-1], [-1,-2], [0,-1], [0,1], [1,2], [2,1], [2,2] ] ],
				["Block", [[0,0], [0,1], [1,0], [1,1] ] ],
				["Boat", [[-1,-1], [-1,0], [0,-1] , [0,1], [1,0] ] ],
				["Tub", [[-1,0], [0,-1], [0,1], [1,0] ] ],
				["Loaf", [[-1,-1], [-1,0], [0,-2], [0,1], [1,-1], [1,1], [2,0] ] ],
				["Bipole", [[-1,-1], [-1,0], [0,-1], [0,0], [1,1], [1,2], [2,1], [2,2] ] ],
				["r-Pentomino", [[-1,0], [-1,1], [0,-1], [0,0], [1,0] ] ] ]
 
				
zellen_liste = []	# list for the indexes of the cells
farben_liste = []	# list for the colours of the indexes


pos_1 = -10 # shows which object you have in muster_liste
pos_2 = -10	# shows the coordinate from the object


""" Captures your motion on the field when you want to add an object """
def liste_hovern(event):
	global muster_liste, pos_1, pos_2
	global box, rows, cols
	global zellen_liste, farben_liste
	
	""" refreshes the colour from the previously created blue objects """
	if an == 0 and pos_1 != -10 and pos_2 != -10:
		zaehlen = 0
		for index in zellen_liste:
			w.itemconfig(index, fill=farben_liste[zaehlen])
			zaehlen += 1
	
		zellen_liste = []
		farben_liste = []
		
		""" creates the blue cells when you hover over the field """
		for i in muster_liste[pos_1][pos_2]:
			#print("Event ", w.find_closest(event.x, event.y), event.x, event.y, rows * cols)
		
			""" checks if you are in the field and not on the border """
			if event.y < box * cols and event.x < box * cols:	
				y = event.y + i[0] * box
				x = event.x + i[1] * box
				
				#print("Anfang ", i[1], x, i[0], y)
				
				""" checks if the object is placed near a border so that it doesn't go out of the field"""
				if y < 0: y = box * rows + y
				elif y >= box * cols: y = y - box * cols
				if x < 0: x = box * rows + x
				elif x >= box * cols: x = x - box * cols
				
				""" prints the cell on the field and puts it with the colour in the outher lists """
				#print("Ende ", i[1], x, i[0], y)
				#print(x,y)
				zelle = w.find_closest(x,y)
				zellen_farbe = w.itemcget(zelle, "fill")
				#print(zellen_farbe)
				w.itemconfig(zelle, fill="blue")
		
				zellen_liste.append(zelle)
				farben_liste.append(zellen_farbe)
		#print(zellen_liste)
		

""" this function rotates the objects """
def liste_drehen(event):
	global an
	global muster_liste, pos_1, pos_2
	global zellen_liste, farben_liste
	if an == 0:
		for index in muster_liste[pos_1][pos_2]:
			hilfe = index[0]
			index[0] = index[1]
			index[1] = hilfe * -1
		liste_hovern(event)


""" this function clears the  (blue) cells created by the hover function """
def liste_leaven(event):
	global zellen_liste, farben_liste
	if an == 0:
		index_zaehler = 0
		for i in zellen_liste:
			w.itemconfig(i, fill=farben_liste[index_zaehler])
			#print(i)
			#print(farben_liste[index_zaehler])
			index_zaehler += 1


""" this function adds the object on the field which you have choosen from the muster_liste """
def liste_klicken(event):
	global gen1
	global gen2
	global zellen_liste, farben_liste
	global pos_1, pos_2
	global an
	
	if an == 0:
		#print(zellen_liste)
		listen_zaehler = 0
		""" goes over the cells from the objects """
		for i in zellen_liste:
			erstes_feld = w.find_closest(1,1)
			index_zaehler = erstes_feld[0] - 1
			changed_index = int(i[0]) - 1
			#print(changed_index, index_zaehler)
			y = 0
			x = 0
			""" get the y, x coords for the array and set there value """
			for y in range(rows):
				for x in range(cols):
					index_zaehler += 1
					if index_zaehler > changed_index: break
				if index_zaehler > changed_index: break	
			#print(y, x)
			if farben_liste[listen_zaehler] == "red":
				w.itemconfig(i, fill="green")
				farben_liste[listen_zaehler] = "green"
				#print("UWU")
				gen1[y][x] = 1
				gen2[y][x] = 1
			elif farben_liste[listen_zaehler] == "green":
				w.itemconfig(i, fill="red")
				farben_liste[listen_zaehler] = "red"	
				#print("OWO")
				gen1[y][x] = 0
				gen2[y][x] = 0		
			else:
				print("WT")
			listen_zaehler += 1
	

""" changes the position for the muster_liste objects that you pick in the gui """

def cell():
	global pos_1, pos_2
	pos_1 = 0
	pos_2 = 1


def glider():
	global pos_1, pos_2
	pos_1 = 1
	pos_2 = 1

def blinker():
	global pos_1, pos_2
	pos_1 = 2
	pos_2 = 1
	

def spaceship():
	global pos_1, pos_2
	pos_1 = 3
	pos_2 = 1
	
def tripole():
	global pos_1, pos_2
	pos_1 = 4
	pos_2 = 1
	
	
def block():
	global pos_1, pos_2
	pos_1 = 5
	pos_2 = 1
	
def boat():
	global pos_1, pos_2
	pos_1 = 6
	pos_2 = 1
	
def tub():
	global pos_1, pos_2
	pos_1 = 7
	pos_2 = 1
	
def loaf():
	global pos_1, pos_2
	pos_1 = 8
	pos_2 = 1
	
def bipole():
	global pos_1, pos_2
	pos_1 = 9
	pos_2 = 1

def r_pentomino():
	global pos_1, pos_2
	pos_1 = 10
	pos_2 = 1	

def feld_ausgabe():
	global gen1
	global gen2
	for i in range(rows):
		for j in range(cols):
			if gen1[i][j] == 1:
				w.create_rectangle(box * j, box * i, box + (box * j), box + (box * i), fill="green")
			else:
				w.create_rectangle(box * j, box * i, box + (box * j), box + (box * i), fill="red")


def resetten():
	global gen_zaehler
	gen_zaehler = 0
	label.config(text="Generation: " + str(gen_zaehler))
	for i in range(rows):
		for j in range(cols):
			gen1[i][j] = 0
			gen2[i][j] = 0
	feld_ausgabe()


def random():
	global gen1
	global gen2
	gen1 = np.array([[randrange(0,2) for i in range(cols)] for j in range(rows)])
	gen2 = np.array(gen1)
	feld_ausgabe()


box = 20 # size for the cells in the canvas
anim_v = 10 # animation velosity
gen_zaehler = 0
an = 0
rows, cols = (20, 20)

sys_zaehler = 0
for x in sys.argv:
	sys_zaehler += 1
	if sys_zaehler == 1: continue
	if sys_zaehler == 2:
		rows = int(x)
		cols = int(x)


""" arrays for the field """
gen1 = np.array([[0 for i in range(cols)] for j in range(rows)])
gen2 = np.array(gen1)


master = Tk()
master.title("Game of Life")

""" the menus for the gui """
menu = Menu(master)
master.config(menu=menu)
fieldmenu = Menu(menu)
menu.add_cascade(label="Field", menu=fieldmenu)
fieldmenu.add_command(label="Random", command=random)
fieldmenu.add_command(label="Reset", command=resetten)


static_objects_menu = Menu(menu)
menu.add_cascade(label="Still lifes", menu=static_objects_menu)
static_objects_menu.add_command(label="Cell", command=cell)
static_objects_menu.add_command(label="Block", command=block)
static_objects_menu.add_command(label="Boat", command=boat)
static_objects_menu.add_command(label="Tub", command=tub)
static_objects_menu.add_command(label="Loaf", command=loaf)

oscillators_menu = Menu(menu)
menu.add_cascade(label="Oscillators", menu=oscillators_menu)
oscillators_menu.add_command(label="Blinker", command=blinker)
oscillators_menu.add_command(label="Tripole", command=tripole)
oscillators_menu.add_command(label="Bipole", command=bipole)

spaceship_menu = Menu(menu)
menu.add_cascade(label="Spaceships", menu=spaceship_menu)
spaceship_menu.add_command(label="Glider", command=glider)
spaceship_menu.add_command(label="Lightweight Spaceship", command=spaceship)

pentomino_menu = Menu(menu)
menu.add_cascade(label="Pentomino", menu=pentomino_menu)
pentomino_menu.add_command(label="r-Pentomino", command=r_pentomino)

exit_menu = Menu(menu)
menu.add_cascade(label="Exit", menu=exit_menu)
exit_menu.add_command(label="Quit", command=master.destroy)


label = tk.Label(master, text="Generation: " )
label.pack()
w = Canvas(master, width=box*rows, height=box*cols)

""" mouse binds """
w.bind("<Motion>", liste_hovern)
w.bind("<Leave>", liste_leaven)
w.bind("<Button-1>", liste_klicken)
w.bind("<Button-3>", liste_drehen)
w.pack()

feld_ausgabe()


button_starten = Button(master, text='Start/Stop', width=10, command=an_aus)
button_starten.pack(side=LEFT)
regler = Scale(master, from_=10, to=1000, length=300, orient=HORIZONTAL)
regler.set(anim_v)
regler.pack(side=LEFT)

	

master.mainloop()
