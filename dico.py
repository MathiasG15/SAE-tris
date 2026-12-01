# -*- coding: utf-8 -*-
"""
Created on Sun Nov  9 19:54:32 2025

@author: matha
"""


def charger_dico(fichier):
    """Lit un fichier texte et retourne une liste de lignes (sans les sauts de ligne)."""
    with open(fichier, "r", encoding="utf-8") as f:
        liste = f.read().splitlines()
    return liste





def dicoNiveau(dico:list,taille:int):
    dicoJeu=[]
    
    
    for elt in dico :
        if len(elt)==taille:
            dicoJeu.append(elt)
    return dicoJeu
        
    
    
    