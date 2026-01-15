"""
Module traitant un fichier
"""
import csv

#### Imports et définition des variables globales
FILENAME = "listes.csv"

#### Fonctions secondaires

def read_data(filename):
    """
    Retourne le contenu du fichier <filename> sous forme de liste de listes d'entiers.
    """
    with open(filename, mode='r', encoding='utf8') as f:# On ouvre le fichier
        reader = csv.reader(f, delimiter=';')   # Puis on le lit en précisant le délémiteur
        l = [[int(num) for num in row if num] for row in reader]
        # Et on converti chaque ligne de texte à chiffre
    return l

def get_list_k(data, k):
    """
    Retourne la liste à l'indice k
    """
    return data[k]

def get_first(l):
    """
    Retourne le premier élément d'une liste
    """
    return l[0]

def get_last(l):
    """
    Retourne le dernier élément d'une liste
    """
    return l[-1]

def get_max(l):
    """
    Retourne le maximum d'une liste
    """
    return max(l)

def get_min(l):
    """
    Retourne le minimum d'une liste
    """
    return min(l)

def get_sum(l):
    """
    Retourne la somme de tous les chiffres d'une liste
    """
    somme = 0
    for valeur in l:    # On parcourt simplement la liste et fait l'addition
        somme += valeur
    return somme

#### Fonction principale

def main():
    """
    Fonction main du module de traitement de fichier 
    """
    data = read_data(FILENAME)
    for i, l in enumerate(data):
        print(i, l)
    k = 37
    print(k, get_list_k(data, 37))

if __name__ == "__main__":
    main()
