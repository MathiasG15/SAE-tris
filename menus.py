# -*- coding: utf-8 -*-
"""
Created on Sun Nov  9 20:22:40 2025

@author: matha
"""

import random


def menuNiveau():
    niveau=0
    while niveau not in [1,2,3]:
        niveau=int(input("Entrez le niveau du jeu : (1, 2, 3) " ))
    return niveau




def longueur(niveau:int):
    long:int
    if niveau==1:
        long=random.randint(2,6)
    elif niveau==2:
        long=random.randint(7,10)
    elif niveau==3:
        long=random.randint(11,15)
    
    return long




def entrerMot(longueur,dico):
    lMot=0
    mot=""
    texte="Entrez un mot de longueur "+str(longueur)+" :"
    while not lMot==longueur and not mot in dico:
        mot=input(texte)

    return mot