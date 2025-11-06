"""Programme qui determine si un nombre est premier ou non"""

#### Fonction secondaire


def isprime(p):
    """parametre: entier naturel p
       test si cette entier est un nombre premier
       retourne: un boolean qui indique si c'est un nombre premier ou pas"""
    if p in (0, 1):
        return False
    if p==2:
        return True
    for i in range(2,p):
        if p % i == 0:
            return False
    return True

#### Fonction principale


def main():
    """permet de lancer la fonction isprime avec un parametre donne"""
    # vos appels à la fonction secondaire ici

    for n in range(100):
        if isprime(n):
            print(n, end=", ")

    print()


if __name__ == "__main__":
    main()
