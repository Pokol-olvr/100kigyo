import random

#szavak listája

words = ["kirakó","kutyaütő","elme","alabástrom","abraka"]

#számláló és ciklus feltétel

guessing = False
hiba = 0
talalat = 0

#random szo kiválasztása és darabolása 

def SzoElokeszito (words):
    randomSzo = random.choice(words)
    randomSzoLista = []
    for i in range(len(randomSzo)):
        randomSzoLista.append(randomSzo[i]) 
    return randomSzo, randomSzoLista
    
#print(SzoElokeszito(words)) # output teszt 

