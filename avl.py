"""
Módulo AVL - Implementação de Árvore AVL (Adelson-Velsky e Landis)

A árvore AVL é uma árvore binária de busca auto-balanceada.
Mantém a propriedade de que a diferença de altura entre subárvores
esquerda e direita de qualquer nó é no máximo 1.
"""

from node import Node


class AVL:
    """
    Árvore AVL (Adelson-Velsky e Landis).
    
    Características:
    - É uma BST balanceada
    - Fator de balanceamento de cada nó está entre -1 e 1
    - Realiza rotações automáticas para manter o balanceamento
    - Garante altura O(log n) para operações
    """
    
    def __init__(self):
        """Inicializa uma árvore AVL vazia."""
        self.root = None
        self.rotacoes = 0  # Contador de rotações realizadas
    
    def inserir(self, id_val: int, nome: str) -> bool:
        """
        Insere um novo nó na árvore AVL e balanceia automaticamente.
        
        Args:
            id_val: Identificador único do elemento
            nome: Nome do elemento
            
        Returns:
            True se inserção foi bem-sucedida, False se id já existe
        """
        novo_root = self._inserir_recursivo(self.root, id_val, nome)
        if novo_root is None:
            return False  # ID já existe
        self.root = novo_root
        return True
    
    def _inserir_recursivo(self, node: Node, id_val: int, nome: str) -> Node:
        """
        Método auxiliar recursivo para inserção.
        
        Args:
            node: Nó atual na recursão
            id_val: ID a ser inserido
            nome: Nome do elemento
            
        Returns:
            Nó raiz da subárvore (balanceada) ou None se ID já existe
        """
        # Inserção padrão de BST
        if node is None:
            return Node(id_val, nome)
        
        if id_val < node.id:
            novo_filho = self._inserir_recursivo(node.left, id_val, nome)
            if novo_filho is None:
                return None  # ID já existe
            node.left = novo_filho
            node.left.parent = node
        elif id_val > node.id:
            novo_filho = self._inserir_recursivo(node.right, id_val, nome)
            if novo_filho is None:
                return None  # ID já existe
            node.right = novo_filho
            node.right.parent = node
        else:
            # ID já existe
            return None
        
        # Atualiza altura do nó atual
        node.height = 1 + max(self._altura_no(node.left), 
                              self._altura_no(node.right))
        
        # Calcula fator de balanceamento
        fator_balanceamento = self._fator_balanceamento(node)
        
        # Casos de desbalanceamento
        
        # Rotação simples à direita (Left Left)
        if fator_balanceamento > 1 and id_val < node.left.id:
            return self._rotacao_direita(node)
        
        # Rotação simples à esquerda (Right Right)
        if fator_balanceamento < -1 and id_val > node.right.id:
            return self._rotacao_esquerda(node)
        
        # Rotação dupla esquerda-direita (Left Right)
        if fator_balanceamento > 1 and id_val > node.left.id:
            node.left = self._rotacao_esquerda(node.left)
            return self._rotacao_direita(node)
        
        # Rotação dupla direita-esquerda (Right Left)
        if fator_balanceamento < -1 and id_val < node.right.id:
            node.right = self._rotacao_direita(node.right)
            return self._rotacao_esquerda(node)
        
        return node
    
    def buscar(self, id_val: int) -> Node:
        """
        Busca um nó pelo ID.
        
        Args:
            id_val: ID a ser buscado
            
        Returns:
            Nó encontrado ou None se não existir
        """
        return self._buscar_recursivo(self.root, id_val)
    
    def _buscar_recursivo(self, node: Node, id_val: int) -> Node:
        """
        Método auxiliar recursivo para busca.
        
        Args:
            node: Nó atual na recursão
            id_val: ID a ser buscado
            
        Returns:
            Nó encontrado ou None
        """
        if node is None or node.id == id_val:
            return node
        
        if id_val < node.id:
            return self._buscar_recursivo(node.left, id_val)
        else:
            return self._buscar_recursivo(node.right, id_val)
    
    def remover(self, id_val: int) -> bool:
        """
        Remove um nó da árvore AVL e balanceia automaticamente.
        
        Args:
            id_val: ID do nó a ser removido
            
        Returns:
            True se remoção foi bem-sucedida, False se nó não existe
        """
        if self.buscar(id_val) is None:
            return False
        
        self.root = self._remover_recursivo(self.root, id_val)
        return True
    
    def _remover_recursivo(self, node: Node, id_val: int) -> Node:
        """
        Remove um nó recursivamente e balanceia a árvore.
        
        Args:
            node: Nó atual
            id_val: ID a ser removido
            
        Returns:
            Nó raiz da subárvore (balanceada)
        """
        if node is None:
            return node
        
        # Busca o nó a ser removido
        if id_val < node.id:
            node.left = self._remover_recursivo(node.left, id_val)
        elif id_val > node.id:
            node.right = self._remover_recursivo(node.right, id_val)
        else:
            # Nó encontrado
            # Caso 1 ou 2: nó tem 0 ou 1 filho
            if node.left is None:
                temp = node.right
                node = None
                return temp
            elif node.right is None:
                temp = node.left
                node = None
                return temp
            
            # Caso 3: nó tem 2 filhos
            # Encontra o sucessor (menor da subárvore direita)
            temp = self._encontrar_minimo(node.right)
            # Copia os dados
            node.id = temp.id
            node.nome = temp.nome
            # Remove o sucessor
            node.right = self._remover_recursivo(node.right, temp.id)
        
        # Se a árvore tinha apenas um nó
        if node is None:
            return node
        
        # Atualiza altura
        node.height = 1 + max(self._altura_no(node.left),
                              self._altura_no(node.right))
        
        # Calcula fator de balanceamento
        fator_balanceamento = self._fator_balanceamento(node)
        
        # Balanceamento após remoção
        
        # Rotação simples à direita (Left Left)
        if fator_balanceamento > 1 and self._fator_balanceamento(node.left) >= 0:
            return self._rotacao_direita(node)
        
        # Rotação simples à esquerda (Right Right)
        if fator_balanceamento < -1 and self._fator_balanceamento(node.right) <= 0:
            return self._rotacao_esquerda(node)
        
        # Rotação dupla esquerda-direita (Left Right)
        if fator_balanceamento > 1 and self._fator_balanceamento(node.left) < 0:
            node.left = self._rotacao_esquerda(node.left)
            return self._rotacao_direita(node)
        
        # Rotação dupla direita-esquerda (Right Left)
        if fator_balanceamento < -1 and self._fator_balanceamento(node.right) > 0:
            node.right = self._rotacao_direita(node.right)
            return self._rotacao_esquerda(node)
        
        return node
    
    def _encontrar_minimo(self, node: Node) -> Node:
        """
        Encontra o nó com menor ID na subárvore.
        
        Args:
            node: Raiz da subárvore
            
        Returns:
            Nó com menor ID
        """
        if node is None or node.left is None:
            return node
        return self._encontrar_minimo(node.left)
    
    def _altura_no(self, node: Node) -> int:
        """
        Retorna a altura de um nó.
        
        Args:
            node: Nó a verificar
            
        Returns:
            Altura do nó (0 se None)
        """
        if node is None:
            return 0
        return node.height
    
    def _fator_balanceamento(self, node: Node) -> int:
        """
        Calcula o fator de balanceamento de um nó.
        
        Args:
            node: Nó a verificar
            
        Returns:
            Fator de balanceamento (altura_esquerda - altura_direita)
        """
        if node is None:
            return 0
        return self._altura_no(node.left) - self._altura_no(node.right)
    
    def _rotacao_direita(self, y: Node) -> Node:
        """
        Realiza rotação simples à direita.
        
        Args:
            y: Nó desbalanceado
            
        Returns:
            Nova raiz da subárvore
        """
        self.rotacoes += 1
        
        x = y.left
        T2 = x.right
        
        # Realiza rotação
        x.right = y
        y.left = T2
        
        # Atualiza pais
        if y.parent:
            if y.parent.left == y:
                y.parent.left = x
            else:
                y.parent.right = x
        else:
            self.root = x
        x.parent = y.parent
        y.parent = x
        if T2:
            T2.parent = y
        
        # Atualiza alturas
        y.height = 1 + max(self._altura_no(y.left),
                           self._altura_no(y.right))
        x.height = 1 + max(self._altura_no(x.left),
                           self._altura_no(x.right))
        
        return x
    
    def _rotacao_esquerda(self, x: Node) -> Node:
        """
        Realiza rotação simples à esquerda.
        
        Args:
            x: Nó desbalanceado
            
        Returns:
            Nova raiz da subárvore
        """
        self.rotacoes += 1
        
        y = x.right
        T2 = y.left
        
        # Realiza rotação
        y.left = x
        x.right = T2
        
        # Atualiza pais
        if x.parent:
            if x.parent.left == x:
                x.parent.left = y
            else:
                x.parent.right = y
        else:
            self.root = y
        y.parent = x.parent
        x.parent = y
        if T2:
            T2.parent = x
        
        # Atualiza alturas
        x.height = 1 + max(self._altura_no(x.left),
                           self._altura_no(x.right))
        y.height = 1 + max(self._altura_no(y.left),
                           self._altura_no(y.right))
        
        return y
    
    def in_order(self) -> list:
        """
        Retorna lista de nós em ordem crescente (percurso in-order).
        
        Returns:
            Lista de nós ordenados por ID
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
        if node is not None:
            self._in_order_recursivo(node.left, resultado)
            resultado.append(node)
            self._in_order_recursivo(node.right, resultado)
    
    def altura(self) -> int:
        """
        Calcula a altura da árvore.
        
        Returns:
            Altura da árvore (0 se vazia)
        """
        return self._altura_no(self.root)
    
    def contar_nos(self) -> int:
        """
        Conta o número total de nós na árvore.
        
        Returns:
            Número de nós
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
        if node is None:
            return 0
        
        return (1 + 
                self._contar_nos_recursivo(node.left) + 
                self._contar_nos_recursivo(node.right))

