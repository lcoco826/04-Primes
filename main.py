"""TP Nombres Premiers, 19.09"""

from math import sqrt

#### Fonction secondaire

def isprime(p : int) -> bool :
    """Détermine si p est premier en renvoyant un booléen"""
    # cas particuliers
    if p == 2:
        return True # 2
    if p <= 1 :
        return False # 0 ou 1
    if p%2 == 0:
        return False # pairs
    # test général
    r=int(sqrt(p))
    for i in range(3, r+1, 2):
        if p%i == 0:
            return False
    return True


#### Fonction principale

def main():
    """Affiche les nombres premiers inférieurs à 100"""
    for n in range(100):
        if isprime(n):
            print(n, end=", ")
    print()


if __name__ == "__main__":
    main()
