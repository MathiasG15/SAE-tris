# -*- coding: utf-8 -*-
"""
Created on Wed Nov  5 20:18:36 2025

@author: matha
"""

import random
import affichage
import dico
import menus


mots = dico.charger_dico("dictionnaire.py")


estTrouve:bool
nbEssaies:int


# print("taille du mot ",len(motATrouver))
# motTeste=input("Entrez un mot à tester : ")
 

niveau:int
longueur:int

estTrouve=False
nbEssaies=0

niveau=menus.menuNiveau()
longueur=menus.longueur(niveau)


dico=dico.dicoNiveau(mots,longueur)
motATrouver=dico[random.randint(0,len(dico)-1)]
    
while estTrouve==False and nbEssaies <6:
    
     
    motTeste=menus.entrerMot(longueur,dico)
    
    if motTeste==motATrouver:
       estTrouve=True
       
    
    print(affichage.resultat(motTeste,motATrouver))
    #print(motATrouver)
    
    
    nbEssaies+=1