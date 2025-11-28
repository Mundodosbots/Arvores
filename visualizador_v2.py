"""
Módulo Visualizador V2 - Visualização melhorada das árvores
Visualização mais próxima das imagens fornecidas
"""

from typing import Optional, List, Tuple
from node import Node


def visualizar_arvore_melhorada(arvore, nome_tipo: str):
    """
    Visualiza uma árvore de forma visual, similar às imagens fornecidas.
    Usa uma representação mais gráfica com nós destacados e conexões claras.
    
    Args:
        arvore: Instância da árvore
        nome_tipo: Nome do tipo de árvore
    """
    print("\n" + "=" * 120)
    print(f"VISUALIZAÇÃO: {nome_tipo}".center(120))
    print("=" * 120)
    
    root = arvore.root
    is_rb = hasattr(arvore, 'NIL')
    
    if root is None or (is_rb and root == arvore.NIL):
        print("\nÁrvore vazia!")
        print("=" * 120)
        return
    
    altura_total = arvore.altura()
    total_nos = arvore.contar_nos()
    
    print(f"\n📊 Estatísticas:")
    print(f"   • Altura total: {altura_total}")
    print(f"   • Total de nós: {total_nos}")
    if hasattr(arvore, 'rotacoes'):
        print(f"   • Rotações realizadas: {arvore.rotacoes}")
    
    # Limita profundidade para visualização
    # Para árvores pequenas (até 8 níveis), mostra tudo
    # Para árvores médias (9-15), mostra 6-7 níveis
    # Para árvores grandes, mostra 4-5 níveis
    if altura_total <= 8:
        max_niveis = altura_total
    elif altura_total <= 15:
        max_niveis = 7
    else:
        max_niveis = 5
    
    if altura_total > max_niveis:
        print(f"\n⚠ Mostrando apenas os primeiros {max_niveis} níveis (de {altura_total} total)")
    
    print("\n" + "─" * 120)
    print("ESTRUTURA DA ÁRVORE:\n")
    
    # Desenha a árvore de forma hierárquica melhorada
    _desenhar_arvore_melhorada(root, "", True, max_niveis, 0, is_rb, arvore.NIL if is_rb else None)
    
    if altura_total > max_niveis:
        print(f"\n   ... (árvore continua)")
        print(f"   Total de {total_nos} nós em {altura_total} níveis")
    
    print("\n" + "─" * 120)
    
    # Legenda
    print("\n📖 LEGENDA:")
    if is_rb:
        print("   ● = Nó Preto (Black)")
        print("   ○ = Nó Vermelho (Red)")
        print("   └── = Conexão descendente (último filho)")
        print("   ├── = Conexão descendente (não é o último)")
        print("   │   = Linha vertical conectando níveis")
    else:
        print("   ┌─número─┐ = ID do nó")
        print("   └── = Conexão descendente (último filho)")
        print("   ├── = Conexão descendente (não é o último)")
        print("   │   = Linha vertical conectando níveis")
    
    print("=" * 120)


def _desenhar_arvore_melhorada(node: Optional[Node], prefixo: str, is_ultimo: bool,
                                max_prof: int, nivel_atual: int, is_rb: bool, nil_node):
    """
    Desenha a árvore de forma melhorada, com nós mais destacados.
    """
    if nivel_atual >= max_prof:
        return
    
    if is_rb and node == nil_node:
        return
    
    if node is None:
        return
    
    # Desenha o nó atual de forma mais visual
    if is_rb:
        # Red-Black: mostra cor claramente com símbolos maiores
        if node.color == Node.BLACK:
            no_repr = f"● {node.id:>3}"  # Alinha números à direita
        else:
            no_repr = f"○ {node.id:>3}"  # Nó vermelho
    else:
        # BST/AVL: mostra número em caixa destacada
        no_repr = f"┌─{node.id:>3}─┐"  # Caixa mais destacada
    
    # Conector
    conector = "└── " if is_ultimo else "├── "
    print(prefixo + conector + no_repr)
    
    # Prepara prefixo para filhos
    novo_prefixo = prefixo + ("    " if is_ultimo else "│   ")
    
    # Processa filhos
    filhos = []
    if node.left is not None and (not is_rb or node.left != nil_node):
        filhos.append(node.left)
    if node.right is not None and (not is_rb or node.right != nil_node):
        filhos.append(node.right)
    
    # Desenha filhos
    for i, filho in enumerate(filhos):
        is_ultimo_filho = (i == len(filhos) - 1)
        _desenhar_arvore_melhorada(filho, novo_prefixo, is_ultimo_filho,
                                  max_prof, nivel_atual + 1, is_rb, nil_node)


def visualizar_arvores_100_elementos():
    """
    Cria e visualiza as três árvores com aproximadamente 100 elementos.
    Usa a visualização melhorada.
    """
    from bst import BST
    from avl import AVL
    from red_black import RedBlackTree
    from testes import gerar_dados
    
    print("\n" + "=" * 120)
    print("VISUALIZAÇÃO DAS ÁRVORES COM ~100 ELEMENTOS".center(120))
    print("=" * 120)
    
    # Gera dados
    dados = gerar_dados(100)
    print(f"\n📦 Gerando {len(dados)} elementos...\n")
    
    # Cria e popula BST
    print("🌳 Criando BST (Árvore Binária de Busca)...")
    bst = BST()
    for id_val, nome in dados:
        bst.inserir(id_val, nome)
    visualizar_arvore_melhorada(bst, "BST (Árvore Binária de Busca)")
    
    # Cria e popula AVL
    print("\n🌳 Criando AVL (Árvore AVL)...")
    avl = AVL()
    for id_val, nome in dados:
        avl.inserir(id_val, nome)
    visualizar_arvore_melhorada(avl, "AVL (Árvore AVL)")
    
    # Cria e popula Red-Black
    print("\n🌳 Criando Red-Black Tree (Árvore Rubro-Negra)...")
    rb = RedBlackTree()
    for id_val, nome in dados:
        rb.inserir(id_val, nome)
    visualizar_arvore_melhorada(rb, "Red-Black Tree (Árvore Rubro-Negra)")
    
    print("\n" + "=" * 120)
    print("VISUALIZAÇÃO CONCLUÍDA!".center(120))
    print("=" * 120)

