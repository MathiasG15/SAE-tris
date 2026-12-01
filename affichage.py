# -*- coding: utf-8 -*-
"""
Created on Wed Nov  5 21:00:53 2025

@author: matha
"""


import os


def clear():
    # Efface la console selon le système d’exploitation
    os.system('cls' if os.name == 'nt' else 'clear')
   




def couleurLettreCorrecte(lettre):
    return "\033[43;37m" + lettre + "\033[0m"
    
def couleurLettreMalPlacee(lettre):
       return "\033[44;37m" + lettre + "\033[0m"
    
def couleurLettreAbsente(lettre):
       return "\033[41;37m" + lettre + "\033[0m"




def resultat(motTeste:str,motATrouver:str):
    output:str
    output=""
    
    if motTeste==motATrouver:
        print("Mot trouvé !")
    else :
        for nchar in range(len(motATrouver)):    
            if motATrouver[nchar]==motTeste[nchar]:
                output+=couleurLettreCorrecte(motTeste[nchar])
            elif motTeste[nchar] in motATrouver :
                output+=couleurLettreMalPlacee(motTeste[nchar])
            else :
                output+=couleurLettreAbsente(motTeste[nchar])

    
    return output
                 
                