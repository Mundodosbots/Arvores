"""
Módulo BST - Implementação de Árvore Binária de Busca (Binary Search Tree)
"""

from node import Node


class BST:
    """
    Árvore Binária de Busca (Binary Search Tree).
    
    Propriedade: Para cada nó, todos os valores na subárvore esquerda são menores
    e todos os valores na subárvore direita são maiores que o valor do nó.
    """
    
    def __init__(self):
        """Inicializa uma árvore BST vazia."""
        self.root = None
    
    def inserir(self, id_val: int, nome: str) -> bool:
        """
        Insere um novo nó na árvore (versão iterativa para evitar stack overflow).
        
        Args:
            id_val: Identificador único do elemento
            nome: Nome do elemento
            
        Returns:
            True se inserção foi bem-sucedida, False se id já existe
        """
        if self.root is None:
            self.root = Node(id_val, nome)
            return True
        
        # Versão iterativa para evitar problemas de recursão profunda
        atual = self.root
        while True:
            if id_val < atual.id:
                if atual.left is None:
                    atual.left = Node(id_val, nome, atual)
                    return True
                atual = atual.left
            elif id_val > atual.id:
                if atual.right is None:
                    atual.right = Node(id_val, nome, atual)
                    return True
                atual = atual.right
            else:
                # ID já existe
                return False
    
    def buscar(self, id_val: int) -> Node:
        """
        Busca um nó pelo ID (versão iterativa para evitar stack overflow).
        
        Args:
            id_val: ID a ser buscado
            
        Returns:
            Nó encontrado ou None se não existir
        """
        atual = self.root
        while atual is not None:
            if id_val == atual.id:
                return atual
            elif id_val < atual.id:
                atual = atual.left
            else:
                atual = atual.right
        return None
    
    def remover(self, id_val: int) -> bool:
        """
        Remove um nó da árvore.
        
        Args:
            id_val: ID do nó a ser removido
            
        Returns:
            True se remoção foi bem-sucedida, False se nó não existe
        """
        node = self.buscar(id_val)
        if node is None:
            return False
        
        self._remover_no(node)
        return True
    
    def _remover_no(self, node: Node):
        """
        Remove um nó específico da árvore (versão iterativa para evitar stack overflow).
        
        Args:
            node: Nó a ser removido
        """
        # Caso 1: Nó é folha (sem filhos)
        if node.left is None and node.right is None:
            if node.parent is None:
                self.root = None
            elif node.parent.left == node:
                node.parent.left = None
            else:
                node.parent.right = None
        
        # Caso 2: Nó tem apenas um filho
        elif node.left is None:
            self._substituir_no(node, node.right)
        elif node.right is None:
            self._substituir_no(node, node.left)
        
        # Caso 3: Nó tem dois filhos
        else:
            # Encontra o sucessor (menor nó da subárvore direita)
            sucessor = self._encontrar_minimo(node.right)
            # Substitui os valores
            node.id = sucessor.id
            node.nome = sucessor.nome
            # Remove o sucessor (iterativamente para evitar recursão profunda)
            self._remover_no_iterativo(sucessor)
    
    def _remover_no_iterativo(self, node: Node):
        """
        Remove um nó específico iterativamente (para evitar recursão profunda).
        
        Args:
            node: Nó a ser removido
        """
        atual = node
        while True:
            # Caso 1: Nó é folha (sem filhos)
            if atual.left is None and atual.right is None:
                if atual.parent is None:
                    self.root = None
                elif atual.parent.left == atual:
                    atual.parent.left = None
                else:
                    atual.parent.right = None
                break
            
            # Caso 2: Nó tem apenas um filho
            elif atual.left is None:
                self._substituir_no(atual, atual.right)
                break
            elif atual.right is None:
                self._substituir_no(atual, atual.left)
                break
            
            # Caso 3: Nó tem dois filhos - encontra sucessor e continua
            else:
                sucessor = self._encontrar_minimo(atual.right)
                atual.id = sucessor.id
                atual.nome = sucessor.nome
                atual = sucessor
    
    def _substituir_no(self, node: Node, novo_filho: Node):
        """
        Substitui um nó por outro na árvore.
        
        Args:
            node: Nó a ser substituído
            novo_filho: Novo nó que ocupará a posição
        """
        if novo_filho is not None:
            novo_filho.parent = node.parent
        
        if node.parent is None:
            self.root = novo_filho
        elif node.parent.left == node:
            node.parent.left = novo_filho
        else:
            node.parent.right = novo_filho
    
    def _encontrar_minimo(self, node: Node) -> Node:
        """
        Encontra o nó com menor ID na subárvore.
        
        Args:
            node: Raiz da subárvore
            
        Returns:
            Nó com menor ID
        """
        while node.left is not None:
            node = node.left
        return node
    
    def in_order(self) -> list:
        """
        Retorna lista de nós em ordem crescente (percurso in-order iterativo).
        
        Returns:
            Lista de nós ordenados por ID
        """
        resultado = []
        pilha = []
        atual = self.root
        
        # Versão iterativa usando pilha para evitar recursão profunda
        while atual is not None or len(pilha) > 0:
            # Vai até o nó mais à esquerda
            while atual is not None:
                pilha.append(atual)
                atual = atual.left
            
            # Processa o nó do topo da pilha
            atual = pilha.pop()
            resultado.append(atual)
            
            # Vai para a subárvore direita
            atual = atual.right
        
        return resultado
    
    def altura(self) -> int:
        """
        Calcula a altura da árvore (versão iterativa usando BFS).
        
        Returns:
            Altura da árvore (0 se vazia)
        """
        if self.root is None:
            return 0
        
        # Usa BFS (busca em largura) para calcular altura iterativamente
        fila = [(self.root, 1)]  # (nó, nível)
        altura_max = 0
        
        while fila:
            node, nivel = fila.pop(0)
            altura_max = max(altura_max, nivel)
            
            if node.left is not None:
                fila.append((node.left, nivel + 1))
            if node.right is not None:
                fila.append((node.right, nivel + 1))
        
        return altura_max
    
    def contar_nos(self) -> int:
        """
        Conta o número total de nós na árvore (versão iterativa).
        
        Returns:
            Número de nós
        """
        if self.root is None:
            return 0
        
        # Usa BFS para contar nós iterativamente
        contador = 0
        fila = [self.root]
        
        while fila:
            node = fila.pop(0)
            contador += 1
            
            if node.left is not None:
                fila.append(node.left)
            if node.right is not None:
                fila.append(node.right)
        
        return contador

