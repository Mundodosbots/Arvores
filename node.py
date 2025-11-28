"""
Módulo Node - Classe base para representar nós das árvores
"""


class Node:
    """
    Classe que representa um nó genérico para árvores binárias.
    Suporta atributos específicos para AVL (height) e Red-Black (color).
    """
    
    # Constantes para cores (Red-Black Tree)
    RED = "RED"
    BLACK = "BLACK"
    
    def __init__(self, id_val: int, nome: str, parent=None):
        """
        Inicializa um nó.
        
        Args:
            id_val: Identificador único do nó (chave)
            nome: Nome do elemento
            parent: Nó pai (None para raiz)
        """
        self.id = id_val
        self.nome = nome
        self.left = None
        self.right = None
        self.parent = parent
        
        # Atributos específicos para AVL
        self.height = 1
        
        # Atributos específicos para Red-Black Tree
        self.color = Node.RED  # Por padrão, novos nós são vermelhos
    
    def __str__(self):
        """Representação em string do nó."""
        return f"Node(id={self.id}, nome={self.nome})"
    
    def __repr__(self):
        """Representação oficial do nó."""
        return self.__str__()

