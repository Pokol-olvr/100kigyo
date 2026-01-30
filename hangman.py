import random

#szavak listája

words = ["kirakó","kutyaütő","elme","alabástrom","abraka"]

#számláló és ciklus feltétel

guessing = False

#random szo kiválasztása és darabolása 

def szoElokeszito (words):
    randomSzo = random.choice(words)
    Lista = []
    for i in range(len(randomSzo)):
        Lista.append(randomSzo[i]) 
    return Lista

randomSzoLista = szoElokeszito(words)

#print(szoElokeszito(words)) # output teszt 



#comparator fv ami találat esetén listbe rakja az eredmnyt a kiiro fv segítségével.
#ha nincs találat akkor pedig meghívja az akaszto fv-t.

def comparator (randomSzoLista, guess):
    talalat = False
    for i in range(len(randomSzoLista)):
        if guess == randomSzoLista[i]:
            talalat = True
            kiiro() # <- ez fogja kiírni a terminalba az adott betű helyét a listába 
    if talalat == False:
        akaszto() # <- ez fogja az akasztót kiírni

def akaszto():


def kiiro():
    


#comparator("alma","a")

#-----------------------------------------------------------v0.2
