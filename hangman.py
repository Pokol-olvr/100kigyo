import random

title = """ 
 _                                             
| |                                            
| |__   __ _ _ __   __ _ _ __ ___   __ _ _ __  
| '_ \ / _' | '_ \ / _' | '_ ' _ \ / _' | '_ \ 
| | | | (_| | | | | (_| | | | | | | (_| | | | |
|_| |_|\__,_|_| |_|\__, |_| |_| |_|\__,_|_| |_|
                    __/ |                      
                   |___/"""

print(title)

print("Üdvözöllek az akasztófa játékban!")

#szavak listája

words = ["kirakó","kutyaütő","elme","alabástrom","abraka"]

#számláló és ciklus feltétel

guessing = True
eletek = 6
guess = " "

#random szo kiválasztása és darabolása 

def szoElokeszito (words):
    randomSzo = random.choice(words)
    betuLista = []
    for i in range(len(randomSzo)):
        betuLista.append(randomSzo[i]) 
    return betuLista

#random szo méretű üres listát készít

def kiiroLista (randomSzoLista):
    lista = []
    for i in range(len(randomSzoLista)):
        lista.append(" ")
    return lista

#print(kiiroLista("alma"))
#print(szoElokeszito(words)) # output teszt 

randomSzoLista = szoElokeszito(words)
uresLista = kiiroLista(randomSzoLista)

#comparator fv ami találat esetén listbe rakja az eredményt a kiiro fv segítségével.
#ha nincs találat akkor pedig meghívja az akaszto fv-t.

def comparator (randomSzoLista, guess):
    global eletek
    talalat = False
    for i in range(len(randomSzoLista)):
        if guess == randomSzoLista[i]:
            talalat = True
            kiiro(guess,uresLista,i) # <- ez fogja kiírni a terminalba az adott betű helyét a listába 
    if talalat == False:
        print("Nem talált!")
        print(uresLista)
        eletek -= 1
        
        #print(uresLista)
   
#vizualizálja az akasztófát 

def akaszto (eletek):
    if eletek == 6:
        print("""+---+
                 |   |
                     |
                     |
                     |
                     |
              =========""")
    if eletek == 5:
        print("""+---+
                 |   |
                 0   |
                     |
                     |
                     |
              =========""")
    elif eletek == 4:
        print("""+---+
                 |   |
                 0   |
                 |   |
                     |
                     |
              =========""")
    elif eletek == 3:
        print("""+---+
                 |   |
                 0   |
                 |\  |
                     |
                     |
              =========""")
    elif eletek == 2:
        print("""+---+
                 |   |
                 0   |
                /|\  |
                     |
                     |
              =========""")
    elif eletek == 1:
        print("""+---+
                 |   |
                 0   |
                /|\  |
                  \  |
                     |
              =========""")
    elif eletek == 0:
        print("""+---+
                 |   |
                 0   |
                /|\  |
                / \  |
                     |
              =========""")
    

def kiiro (guess,uresLista,i): 
    uresLista[i] = guess

# itt kezdődik a játék

while(guessing):

    print(f"############################- Életek száma: {eletek} -###############################")
    akaszto(eletek)
    guess = input("Írj egy betűt!: ") # üdvözlő fázis
    # hasonlító logika és döntéshozás az eredményről
    comparator(randomSzoLista, guess)

    if ",".join(uresLista) == ",".join(randomSzoLista):
        print("Gratula győztél!")
        guessing = False
        ",".join(uresLista)
    if eletek == 0:
        print("Sajnos vesztettél!")
        guessing = False

