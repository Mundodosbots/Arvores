# Trabalho de Estruturas de Dados - Árvores Binárias de Busca

Implementação completa em Python de três estruturas de árvores binárias de busca:

1. **Árvore Binária de Busca (BST)**
2. **Árvore AVL**
3. **Árvore Rubro-Negra (Red-Black Tree)**

## 📁 Estrutura do Projeto

- `node.py` - Classe base Node para representar nós das árvores
- `bst.py` - Implementação da Árvore Binária de Busca
- `avl.py` - Implementação da Árvore AVL
- `red_black.py` - Implementação da Árvore Rubro-Negra
- `testes.py` - Sistema de testes e coleta de métricas
- `visualizador_v2.py` - Visualização das árvores no terminal
- `main.py` - Arquivo principal - executa todos os testes

## 🚀 Como Executar

```bash
python main.py
```

O programa irá:
1. Exibir explicações sobre cada tipo de árvore
2. Executar testes automatizados com diferentes tamanhos de dados (100, 1.000, 10.000 elementos)
3. Mostrar uma tabela comparativa de resultados
4. Gerar um arquivo CSV com os resultados
5. Visualizar as árvores com ~100 elementos

## 📊 Funcionalidades

### Operações Implementadas

Cada árvore implementa:
- `inserir(id, nome)` - Insere um novo elemento
- `buscar(id)` - Busca um elemento pelo ID
- `remover(id)` - Remove um elemento
- `in_order()` - Percurso in-order (ordem crescente)
- `altura()` - Calcula a altura da árvore
- `contar_nos()` - Conta o número total de nós

### Recursos Especiais

- **AVL e Red-Black**: Contabilizam o número de rotações realizadas
- **Geração automática de dados**: Cria conjuntos de teste com diferentes tamanhos
- **Medição de performance**: Calcula tempos de execução das operações
- **Visualização gráfica**: Mostra a estrutura das árvores no terminal
- **Exportação CSV**: Salva resultados em formato tabular

## 📝 Requisitos

- Python 3.7 ou superior
- Nenhuma biblioteca externa necessária (apenas biblioteca padrão)

## 📈 Resultados

Os testes comparam:
- Tempo de inserção
- Tempo de busca (média)
- Tempo de remoção
- Altura final da árvore
- Número de rotações (AVL e Red-Black)

## 🎯 Características das Árvores

### BST (Árvore Binária de Busca)
- Simples de implementar
- Pode degenerar em lista ligada com dados ordenados
- Altura: O(n) no pior caso, O(log n) no melhor caso

### AVL
- Auto-balanceada
- Altura garantida: O(log n)
- Mais rotações que Red-Black em alguns casos

### Red-Black Tree
- Auto-balanceada
- Altura garantida: O(log n)
- Menos rotações que AVL em alguns casos
- Usa cores (vermelho/preto) para manter propriedades

## 👨‍💻 Autor

Fellipe Tomasella
