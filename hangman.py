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

#szavak listája

words = ["kirakó","kutyaütő","elme","alabástrom","abraka"]

#számláló és ciklus feltétel

guessing = False
eletek = 6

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
uresLista = kiiroLista("alma")

#comparator fv ami találat esetén listbe rakja az eredményt a kiiro fv segítségével.
#ha nincs találat akkor pedig meghívja az akaszto fv-t.

def comparator (randomSzoLista, guess):
    talalat = False
    for i in range(len(randomSzoLista)):
        if guess == randomSzoLista[i]:
            talalat = True
            kiiro(guess,uresLista,i) # <- ez fogja kiírni a terminalba az adott betű helyét a listába 
    if talalat == False:
       #dolgozni kell minuszElet()
    #print(uresLista)

print(eletek)
def akaszto(eletek):
       if eletek == 6:
            print("""  +---+
               |   |
               0   |
                   |
                   |
                   |
            =========""")

def kiiro(guess,uresLista,i): 
    uresLista[i] = guess


comparator("alma","b")

#-----------------------------------------------------------v0.5
