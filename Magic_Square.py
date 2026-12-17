"""
TP 4 Create a Magic Square
2026 - Théo-Félix ADAM

"""

# BIBLIOTHEQUES IMPORTEES
import random as rd
import numpy as np

# VARIABLES

M = np.ones((N, N))



# CLASSE
class MagicSquare:
    """
    Magic Sqare's class
    """
    def __init__(self, N: int) -> np.ndarray:
        """
        Initialisation
        """
        self.__N = N
        



# BOUCLE PRINCIPALE
if __name__ == "__main__":
    
    N = int(input("What is the size of the magic square ?\n"))
    
    square = MagicSquare(N)
    
    
    
    # Classes des tests
    a = A64()
    h = RSA()
    h.cles(512) # longueur clé env = 512 * 4 = 2048 bits
