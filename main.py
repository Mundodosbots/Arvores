"""
Aplicação Principal - Comparação de Estruturas de Árvores

Este programa implementa e compara três tipos de árvores binárias de busca:
1. Árvore Binária de Busca (BST)
2. Árvore AVL
3. Árvore Rubro-Negra (Red-Black Tree)

Autor: Sistema de Estruturas de Dados
"""

from bst import BST
from avl import AVL
from red_black import RedBlackTree
from testes import executar_todos_testes, exibir_tabela_resultados, salvar_csv
from visualizador_v2 import visualizar_arvores_100_elementos


def explicar_arvores():
    """
    Exibe explicações sobre cada tipo de árvore.
    """
    print("\n" + "=" * 80)
    print("SOBRE AS ÁRVORES IMPLEMENTADAS".center(80))
    print("=" * 80)
    print()
    
    print("1. ÁRVORE BINÁRIA DE BUSCA (BST)")
    print("-" * 80)
    print("""
    A BST é uma árvore binária onde cada nó possui uma propriedade fundamental:
    - Todos os valores na subárvore esquerda são menores que o valor do nó
    - Todos os valores na subárvore direita são maiores que o valor do nó
    
    Características:
    • Simples de implementar
    • Operações básicas: O(h) onde h é a altura
    • No pior caso (dados ordenados): altura O(n), operações O(n)
    • No melhor caso (balanceada): altura O(log n), operações O(log n)
    • Não possui balanceamento automático
    
    Vantagens: Implementação simples, eficiente para dados aleatórios
    Desvantagens: Pode degenerar em lista ligada com dados ordenados
    """)
    
    print("2. ÁRVORE AVL")
    print("-" * 80)
    print("""
    A árvore AVL (Adelson-Velsky e Landis) é uma BST auto-balanceada.
    Mantém a propriedade de que a diferença de altura entre as subárvores
    esquerda e direita de qualquer nó é no máximo 1.
    
    Características:
    • É uma BST balanceada automaticamente
    • Fator de balanceamento: |altura_esquerda - altura_direita| ≤ 1
    • Realiza rotações (simples ou dupla) para manter balanceamento
    • Altura garantida: O(log n)
    • Todas as operações: O(log n) no pior caso
    
    Vantagens: Altura balanceada garantida, busca muito eficiente
    Desvantagens: Mais rotações em inserções/remoções frequentes
    """)
    
    print("3. ÁRVORE RUBRO-NEGRA (Red-Black Tree)")
    print("-" * 80)
    print("""
    A árvore Rubro-Negra é uma BST auto-balanceada que usa cores (vermelho/preto)
    para manter propriedades específicas e garantir balanceamento.
    
    Propriedades Rubro-Negras:
    1. Cada nó é vermelho ou preto
    2. A raiz é sempre preta
    3. Todas as folhas (NIL) são pretas
    4. Se um nó é vermelho, seus filhos são pretos
    5. Todos os caminhos de um nó até suas folhas contêm o mesmo número de nós pretos
    
    Características:
    • Altura garantida: O(log n)
    • Menos rotações que AVL em alguns casos
    • Todas as operações: O(log n) no pior caso
    • Boa performance para inserções e remoções frequentes
    
    Vantagens: Balanceamento eficiente, menos rotações que AVL
    Desvantagens: Implementação mais complexa que BST
    """)
    
    print("=" * 80)
    print()


def main():
    """
    Função principal que executa todos os testes e exibe resultados.
    """
    print("\n" + "=" * 80)
    print("APLICAÇÃO DE COMPARAÇÃO DE ÁRVORES BINÁRIAS DE BUSCA".center(80))
    print("=" * 80)
    
    # Exibe explicações sobre as árvores
    explicar_arvores()
    
    # Executa todos os testes
    resultados = executar_todos_testes()
    
    # Exibe tabela de resultados
    exibir_tabela_resultados(resultados)
    
    # Salva resultados em CSV
    print("Salvando resultados em CSV...")
    salvar_csv(resultados)
    
    # Análise comparativa
    print("\n" + "=" * 80)
    print("ANÁLISE COMPARATIVA".center(80))
    print("=" * 80)
    print()
    
    # Agrupa resultados por tamanho
    por_tamanho = {}
    for resultado in resultados:
        tamanho = resultado['tamanho']
        if tamanho not in por_tamanho:
            por_tamanho[tamanho] = []
        por_tamanho[tamanho].append(resultado)
    
    for tamanho in sorted(por_tamanho.keys()):
        print(f"\nPara {tamanho} elementos:")
        print("-" * 80)
        
        resultados_tamanho = por_tamanho[tamanho]
        
        # Encontra melhor altura
        melhor_altura = min(r['altura_final'] for r in resultados_tamanho)
        for r in resultados_tamanho:
            if r['altura_final'] == melhor_altura:
                print(f"  • Menor altura: {r['tipo']} ({melhor_altura})")
        
        # Encontra menor tempo de inserção
        menor_tempo = min(r['tempo_insercao'] for r in resultados_tamanho)
        for r in resultados_tamanho:
            if r['tempo_insercao'] == menor_tempo:
                print(f"  • Menor tempo de inserção: {r['tipo']} ({menor_tempo:.6f}s)")
        
        # Mostra rotações (se aplicável)
        for r in resultados_tamanho:
            if r.get('rotacoes', 0) > 0:
                print(f"  • {r['tipo']} realizou {r['rotacoes']} rotações")
    
    print("\n" + "=" * 80)
    print("TESTES CONCLUÍDOS COM SUCESSO!".center(80))
    print("=" * 80)
    print()
    
    # Visualiza as árvores com ~100 elementos
    print("\n" + "=" * 80)
    print("VISUALIZAÇÃO DAS ÁRVORES".center(80))
    print("=" * 80)
    visualizar_arvores_100_elementos()


if __name__ == "__main__":
    main()

