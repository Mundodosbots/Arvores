"""
Módulo de Testes - Sistema de testes e comparação de performance
"""

import time
from typing import List, Dict, Tuple
from bst import BST
from avl import AVL
from red_black import RedBlackTree


def gerar_dados(tamanho: int) -> List[Tuple[int, str]]:
    """
    Gera um conjunto de dados para testes.
    
    Args:
        tamanho: Número de elementos a gerar
        
    Returns:
        Lista de tuplas (id, nome) com IDs únicos de 1 a tamanho
    """
    dados = []
    for i in range(1, tamanho + 1):
        dados.append((i, f"Elemento_{i}"))
    return dados


def testar_arvore(arvore, dados: List[Tuple[int, str]], tipo: str) -> Dict:
    """
    Testa uma árvore com um conjunto de dados e coleta métricas.
    
    Args:
        arvore: Instância da árvore a ser testada (BST, AVL ou RedBlackTree)
        dados: Lista de tuplas (id, nome) para inserir
        tipo: Nome do tipo de árvore ("BST", "AVL" ou "Red-Black")
        
    Returns:
        Dicionário com métricas coletadas
    """
    tamanho = len(dados)
    
    # Reset contador de rotações se existir
    if hasattr(arvore, 'rotacoes'):
        arvore.rotacoes = 0
    
    # Teste de inserção
    inicio_insercao = time.perf_counter()
    inseridos = 0
    for id_val, nome in dados:
        if arvore.inserir(id_val, nome):
            inseridos += 1
    fim_insercao = time.perf_counter()
    tempo_insercao = fim_insercao - inicio_insercao
    
    # Verifica altura após inserção
    altura_final = arvore.altura()
    
    # Conta nós
    numero_nos = arvore.contar_nos()
    
    # Conta rotações (se aplicável)
    rotacoes = arvore.rotacoes if hasattr(arvore, 'rotacoes') else 0
    
    # Teste de busca (busca alguns elementos aleatórios)
    inicio_busca = time.perf_counter()
    buscas_realizadas = 0
    elementos_para_buscar = min(100, tamanho)  # Busca até 100 elementos
    
    for i in range(1, elementos_para_buscar + 1):
        # Busca elementos distribuídos uniformemente
        id_busca = (i * tamanho) // elementos_para_buscar
        if id_busca == 0:
            id_busca = 1
        if id_busca > tamanho:
            id_busca = tamanho
        
        resultado = arvore.buscar(id_busca)
        if resultado is not None and resultado != arvore.NIL if hasattr(arvore, 'NIL') else True:
            buscas_realizadas += 1
    
    fim_busca = time.perf_counter()
    tempo_busca = fim_busca - inicio_busca
    tempo_busca_medio = tempo_busca / elementos_para_buscar if elementos_para_buscar > 0 else 0
    
    # Teste de remoção (remove alguns elementos)
    elementos_para_remover = min(10, tamanho // 10)  # Remove 10% ou no máximo 10
    inicio_remocao = time.perf_counter()
    removidos = 0
    
    for i in range(1, elementos_para_remover + 1):
        id_remover = (i * tamanho) // elementos_para_remover
        if id_remover == 0:
            id_remover = 1
        if id_remover > tamanho:
            id_remover = tamanho
        
        if arvore.remover(id_remover):
            removidos += 1
    
    fim_remocao = time.perf_counter()
    tempo_remocao = fim_remocao - inicio_remocao
    
    return {
        'tipo': tipo,
        'tamanho': tamanho,
        'inseridos': inseridos,
        'tempo_insercao': tempo_insercao,
        'tempo_busca_medio': tempo_busca_medio,
        'tempo_remocao': tempo_remocao,
        'altura_final': altura_final,
        'numero_nos': numero_nos,
        'rotacoes': rotacoes
    }


def executar_todos_testes() -> List[Dict]:
    """
    Executa testes para todas as árvores com diferentes tamanhos de dados.
    
    Returns:
        Lista de dicionários com resultados de todos os testes
    """
    tamanhos = [100, 1000, 10000]
    resultados = []
    
    print("=" * 80)
    print("INICIANDO TESTES DE PERFORMANCE DAS ÁRVORES")
    print("=" * 80)
    print()
    
    for tamanho in tamanhos:
        print(f"Gerando dados com {tamanho} elementos...")
        dados = gerar_dados(tamanho)
        print(f"Dados gerados: {len(dados)} elementos")
        print()
        
        # Testa BST
        print(f"Testando BST com {tamanho} elementos...")
        bst = BST()
        resultado_bst = testar_arvore(bst, dados, "BST")
        resultados.append(resultado_bst)
        print(f"✓ BST concluído - Altura: {resultado_bst['altura_final']}, "
              f"Tempo inserção: {resultado_bst['tempo_insercao']:.6f}s")
        print()
        
        # Testa AVL
        print(f"Testando AVL com {tamanho} elementos...")
        avl = AVL()
        resultado_avl = testar_arvore(avl, dados, "AVL")
        resultados.append(resultado_avl)
        print(f"✓ AVL concluído - Altura: {resultado_avl['altura_final']}, "
              f"Rotações: {resultado_avl['rotacoes']}, "
              f"Tempo inserção: {resultado_avl['tempo_insercao']:.6f}s")
        print()
        
        # Testa Red-Black
        print(f"Testando Red-Black Tree com {tamanho} elementos...")
        rb = RedBlackTree()
        resultado_rb = testar_arvore(rb, dados, "Red-Black")
        resultados.append(resultado_rb)
        print(f"✓ Red-Black concluído - Altura: {resultado_rb['altura_final']}, "
              f"Rotações: {resultado_rb['rotacoes']}, "
              f"Tempo inserção: {resultado_rb['tempo_insercao']:.6f}s")
        print()
        
        print("-" * 80)
        print()
    
    return resultados


def exibir_tabela_resultados(resultados: List[Dict]):
    """
    Exibe os resultados em uma tabela formatada no terminal.
    
    Args:
        resultados: Lista de dicionários com resultados dos testes
    """
    print("\n" + "=" * 120)
    print("RESULTADOS DOS TESTES".center(120))
    print("=" * 120)
    print()
    
    # Cabeçalho da tabela
    print(f"{'Tipo':<15} {'Tamanho':<10} {'Inseridos':<12} {'Altura':<10} {'Rotações':<12} "
          f"{'Tempo Ins. (s)':<18} {'Tempo Busca (s)':<18} {'Tempo Rem. (s)':<18}")
    print("-" * 120)
    
    # Dados da tabela
    for resultado in resultados:
        tipo = resultado['tipo']
        tamanho = resultado['tamanho']
        inseridos = resultado['inseridos']
        altura = resultado['altura_final']
        rotacoes = resultado['rotacoes'] if 'rotacoes' in resultado else 0
        tempo_ins = resultado['tempo_insercao']
        tempo_busca = resultado['tempo_busca_medio']
        tempo_rem = resultado['tempo_remocao']
        
        print(f"{tipo:<15} {tamanho:<10} {inseridos:<12} {altura:<10} {rotacoes:<12} "
              f"{tempo_ins:<18.6f} {tempo_busca:<18.9f} {tempo_rem:<18.6f}")
    
    print("=" * 120)
    print()


def salvar_csv(resultados: List[Dict], arquivo: str = "resultados_arvores.csv"):
    """
    Salva os resultados em um arquivo CSV.
    
    Args:
        resultados: Lista de dicionários com resultados dos testes
        arquivo: Nome do arquivo CSV a ser criado
    """
    import csv
    
    with open(arquivo, 'w', newline='', encoding='utf-8') as f:
        campos = ['Tipo', 'Tamanho', 'Inseridos', 'Altura', 'Rotações', 
                  'Tempo_Insercao(s)', 'Tempo_Busca_Medio(s)', 'Tempo_Remocao(s)', 'Numero_Nos']
        writer = csv.DictWriter(f, fieldnames=campos)
        
        writer.writeheader()
        for resultado in resultados:
            writer.writerow({
                'Tipo': resultado['tipo'],
                'Tamanho': resultado['tamanho'],
                'Inseridos': resultado['inseridos'],
                'Altura': resultado['altura_final'],
                'Rotações': resultado.get('rotacoes', 0),
                'Tempo_Insercao(s)': f"{resultado['tempo_insercao']:.9f}",
                'Tempo_Busca_Medio(s)': f"{resultado['tempo_busca_medio']:.9f}",
                'Tempo_Remocao(s)': f"{resultado['tempo_remocao']:.9f}",
                'Numero_Nos': resultado['numero_nos']
            })
    
    print(f"✓ Resultados salvos em '{arquivo}'")
    print()

