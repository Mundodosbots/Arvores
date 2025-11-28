"""
Módulo Red-Black Tree - Implementação de Árvore Rubro-Negra

A árvore Rubro-Negra é uma árvore binária de busca auto-balanceada.
Mantém propriedades específicas através de cores (vermelho/preto) nos nós.
"""

from node import Node


class RedBlackTree:
    """
    Árvore Rubro-Negra (Red-Black Tree).
    
    Propriedades:
    1. Cada nó é vermelho ou preto
    2. A raiz é sempre preta
    3. Todas as folhas (NIL) são pretas
    4. Se um nó é vermelho, seus filhos são pretos
    5. Todos os caminhos de um nó até suas folhas contêm o mesmo número de nós pretos
    
    Vantagens:
    - Garante altura O(log n)
    - Menos rotações que AVL em alguns casos
    - Boa performance para inserções e remoções frequentes
    """
    
    def __init__(self):
        """Inicializa uma árvore Rubro-Negra vazia."""
        # Nó sentinela NIL (sempre preto)
        self.NIL = Node(0, "NIL")
        self.NIL.color = Node.BLACK
        self.NIL.left = None
        self.NIL.right = None
        
        self.root = self.NIL
        self.rotacoes = 0  # Contador de rotações realizadas
    
    def inserir(self, id_val: int, nome: str) -> bool:
        """
        Insere um novo nó na árvore Rubro-Negra.
        
        Args:
            id_val: Identificador único do elemento
            nome: Nome do elemento
            
        Returns:
            True se inserção foi bem-sucedida, False se id já existe
        """
        # Verifica se já existe
        if self.buscar(id_val) != self.NIL:
            return False
        
        # Cria novo nó (vermelho por padrão)
        novo_no = Node(id_val, nome)
        novo_no.left = self.NIL
        novo_no.right = self.NIL
        novo_no.color = Node.RED
        
        # Insere como em BST normal
        y = None
        x = self.root
        
        while x != self.NIL:
            y = x
            if novo_no.id < x.id:
                x = x.left
            else:
                x = x.right
        
        novo_no.parent = y
        
        if y is None:
            self.root = novo_no
        elif novo_no.id < y.id:
            y.left = novo_no
        else:
            y.right = novo_no
        
        # Se for raiz, deve ser preta
        if novo_no.parent is None:
            novo_no.color = Node.BLACK
            return True
        
        # Se o avô não existe, não precisa corrigir
        if novo_no.parent.parent is None:
            return True
        
        # Corrige violações das propriedades rubro-negras
        self._corrigir_insercao(novo_no)
        
        return True
    
    def _corrigir_insercao(self, k: Node):
        """
        Corrige violações das propriedades rubro-negras após inserção.
        
        Args:
            k: Nó recém-inserido
        """
        while k.parent is not None and k.parent.color == Node.RED:
            if k.parent == k.parent.parent.right:
                u = k.parent.parent.left  # Tio
                if u.color == Node.RED:
                    # Caso 1: Tio é vermelho
                    u.color = Node.BLACK
                    k.parent.color = Node.BLACK
                    k.parent.parent.color = Node.RED
                    k = k.parent.parent
                else:
                    # Caso 2: Tio é preto
                    if k == k.parent.left:
                        # Caso 2.1: k é filho esquerdo
                        k = k.parent
                        self._rotacao_direita(k)
                    # Caso 2.2: k é filho direito
                    k.parent.color = Node.BLACK
                    k.parent.parent.color = Node.RED
                    self._rotacao_esquerda(k.parent.parent)
            else:
                u = k.parent.parent.right  # Tio
                if u.color == Node.RED:
                    # Caso 1: Tio é vermelho
                    u.color = Node.BLACK
                    k.parent.color = Node.BLACK
                    k.parent.parent.color = Node.RED
                    k = k.parent.parent
                else:
                    # Caso 2: Tio é preto
                    if k == k.parent.right:
                        # Caso 2.1: k é filho direito
                        k = k.parent
                        self._rotacao_esquerda(k)
                    # Caso 2.2: k é filho esquerdo
                    k.parent.color = Node.BLACK
                    k.parent.parent.color = Node.RED
                    self._rotacao_direita(k.parent.parent)
            
            if k == self.root:
                break
        
        self.root.color = Node.BLACK
    
    def remover(self, id_val: int) -> bool:
        """
        Remove um nó da árvore Rubro-Negra.
        
        Args:
            id_val: ID do nó a ser removido
            
        Returns:
            True se remoção foi bem-sucedida, False se nó não existe
        """
        z = self.buscar(id_val)
        if z == self.NIL:
            return False
        
        y = z
        y_original_color = y.color
        
        if z.left == self.NIL:
            x = z.right
            self._transplantar(z, z.right)
        elif z.right == self.NIL:
            x = z.left
            self._transplantar(z, z.left)
        else:
            y = self._encontrar_minimo(z.right)
            y_original_color = y.color
            x = y.right
            
            if y.parent == z:
                x.parent = y
            else:
                self._transplantar(y, y.right)
                y.right = z.right
                y.right.parent = y
            
            self._transplantar(z, y)
            y.left = z.left
            y.left.parent = y
            y.color = z.color
        
        if y_original_color == Node.BLACK:
            self._corrigir_remocao(x)
        
        return True
    
    def _corrigir_remocao(self, x: Node):
        """
        Corrige violações das propriedades rubro-negras após remoção.
        
        Args:
            x: Nó que substituiu o removido
        """
        while x != self.root and x.color == Node.BLACK:
            if x == x.parent.left:
                w = x.parent.right  # Irmão
                if w.color == Node.RED:
                    # Caso 1: Irmão é vermelho
                    w.color = Node.BLACK
                    x.parent.color = Node.RED
                    self._rotacao_esquerda(x.parent)
                    w = x.parent.right
                
                if w.left.color == Node.BLACK and w.right.color == Node.BLACK:
                    # Caso 2: Filhos do irmão são pretos
                    w.color = Node.RED
                    x = x.parent
                else:
                    if w.right.color == Node.BLACK:
                        # Caso 3: Filho direito do irmão é preto
                        w.left.color = Node.BLACK
                        w.color = Node.RED
                        self._rotacao_direita(w)
                        w = x.parent.right
                    
                    # Caso 4: Filho direito do irmão é vermelho
                    w.color = x.parent.color
                    x.parent.color = Node.BLACK
                    w.right.color = Node.BLACK
                    self._rotacao_esquerda(x.parent)
                    x = self.root
            else:
                w = x.parent.left  # Irmão
                if w.color == Node.RED:
                    # Caso 1: Irmão é vermelho
                    w.color = Node.BLACK
                    x.parent.color = Node.RED
                    self._rotacao_direita(x.parent)
                    w = x.parent.left
                
                if w.right.color == Node.BLACK and w.left.color == Node.BLACK:
                    # Caso 2: Filhos do irmão são pretos
                    w.color = Node.RED
                    x = x.parent
                else:
                    if w.left.color == Node.BLACK:
                        # Caso 3: Filho esquerdo do irmão é preto
                        w.right.color = Node.BLACK
                        w.color = Node.RED
                        self._rotacao_esquerda(w)
                        w = x.parent.left
                    
                    # Caso 4: Filho esquerdo do irmão é vermelho
                    w.color = x.parent.color
                    x.parent.color = Node.BLACK
                    w.left.color = Node.BLACK
                    self._rotacao_direita(x.parent)
                    x = self.root
        
        x.color = Node.BLACK
    
    def _transplantar(self, u: Node, v: Node):
        """
        Substitui a subárvore enraizada em u pela subárvore enraizada em v.
        
        Args:
            u: Nó a ser substituído
            v: Nó que substitui
        """
        if u.parent is None:
            self.root = v
        elif u == u.parent.left:
            u.parent.left = v
        else:
            u.parent.right = v
        
        v.parent = u.parent
    
    def buscar(self, id_val: int) -> Node:
        """
        Busca um nó pelo ID.
        
        Args:
            id_val: ID a ser buscado
            
        Returns:
            Nó encontrado ou NIL se não existir
        """
        return self._buscar_recursivo(self.root, id_val)
    
    def _buscar_recursivo(self, node: Node, id_val: int) -> Node:
        """
        Método auxiliar recursivo para busca.
        
        Args:
            node: Nó atual na recursão
            id_val: ID a ser buscado
            
        Returns:
            Nó encontrado ou NIL
        """
        if node == self.NIL or node.id == id_val:
            return node
        
        if id_val < node.id:
            return self._buscar_recursivo(node.left, id_val)
        else:
            return self._buscar_recursivo(node.right, id_val)
    
    def _rotacao_esquerda(self, x: Node):
        """
        Realiza rotação à esquerda.
        
        Args:
            x: Nó sobre o qual realizar a rotação
        """
        self.rotacoes += 1
        
        y = x.right
        x.right = y.left
        
        if y.left != self.NIL:
            y.left.parent = x
        
        y.parent = x.parent
        
        if x.parent is None:
            self.root = y
        elif x == x.parent.left:
            x.parent.left = y
        else:
            x.parent.right = y
        
        y.left = x
        x.parent = y
    
    def _rotacao_direita(self, x: Node):
        """
        Realiza rotação à direita.
        
        Args:
            x: Nó sobre o qual realizar a rotação
        """
        self.rotacoes += 1
        
        y = x.left
        x.left = y.right
        
        if y.right != self.NIL:
            y.right.parent = x
        
        y.parent = x.parent
        
        if x.parent is None:
            self.root = y
        elif x == x.parent.right:
            x.parent.right = y
        else:
            x.parent.left = y
        
        y.right = x
        x.parent = y
    
    def _encontrar_minimo(self, node: Node) -> Node:
        """
        Encontra o nó com menor ID na subárvore.
        
        Args:
            node: Raiz da subárvore
            
        Returns:
            Nó com menor ID
        """
        while node.left != self.NIL:
            node = node.left
        return node
    
    def in_order(self) -> list:
        """
        Retorna lista de nós em ordem crescente (percurso in-order).
        
        Returns:
            Lista de nós ordenados por ID (excluindo NIL)
        """
        resultado = []
        self._in_order_recursivo(self.root, resultado)
        return resultado
    
    def _in_order_recursivo(self, node: Node, resultado: list):
        """
        Método auxiliar recursivo para percurso in-order.
        
        Args:
            node: Nó atual
            resultado: Lista que armazena os nós visitados
        """
        if node != self.NIL:
            self._in_order_recursivo(node.left, resultado)
            resultado.append(node)
            self._in_order_recursivo(node.right, resultado)
    
    def altura(self) -> int:
        """
        Calcula a altura da árvore.
        
        Returns:
            Altura da árvore (0 se vazia)
        """
        return self._altura_recursiva(self.root)
    
    def _altura_recursiva(self, node: Node) -> int:
        """
        Calcula a altura de um nó recursivamente.
        
        Args:
            node: Nó atual
            
        Returns:
            Altura do nó (0 se NIL)
        """
        if node == self.NIL:
            return 0
        
        altura_esquerda = self._altura_recursiva(node.left)
        altura_direita = self._altura_recursiva(node.right)
        
        return max(altura_esquerda, altura_direita) + 1
    
    def contar_nos(self) -> int:
        """
        Conta o número total de nós na árvore.
        
        Returns:
            Número de nós (excluindo NIL)
        """
        return self._contar_nos_recursivo(self.root)
    
    def _contar_nos_recursivo(self, node: Node) -> int:
        """
        Conta nós recursivamente.
        
        Args:
            node: Nó atual
            
        Returns:
            Número de nós na subárvore
        """
        if node == self.NIL:
            return 0
        
        return (1 + 
                self._contar_nos_recursivo(node.left) + 
                self._contar_nos_recursivo(node.right))

