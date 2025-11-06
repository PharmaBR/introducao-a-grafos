# 📊 Aula de Grafos com Python

Projeto didático para aprender sobre **Teoria dos Grafos** usando Python e visualização interativa.

## 🎯 Objetivo

Aprender conceitos básicos de grafos através de exemplos práticos, como modelar relações de amizade entre alunos.

## 📦 Instalação

### Opção 1: Usando uv (Recomendado)

```bash
# Instalar uv (se ainda não tiver)
curl -LsSf https://astral.sh/uv/install.sh | sh

# Criar ambiente virtual e instalar dependências
uv sync
```

### Opção 2: Usando pip tradicional

```bash
# Criar ambiente virtual
python -m venv .venv

# Ativar ambiente virtual
# No macOS/Linux:
source .venv/bin/activate
# No Windows:
.venv\Scripts\activate

# Instalar dependências
pip install -r requirements.txt
```

## 🚀 Como Usar

### 1. Versão Básica (Terminal)
```bash
python main.py
```

### 2. Versão Interativa (HTML)
```bash
python versao_html.py
```

Isso vai gerar um arquivo `amizades.html` que você pode abrir no navegador para visualizar o grafo de forma interativa!

## 📚 O que você vai aprender

- ✅ O que são grafos (vértices e arestas)
- ✅ Como representar relações usando grafos
- ✅ Visualização de grafos
- ✅ Biblioteca NetworkX (grafos básicos)
- ✅ Biblioteca Pyvis (visualização interativa)

## 🔧 Estrutura do Projeto

```
grafos/
├── main.py           # Versão básica com NetworkX
├── versao_html.py    # Versão interativa com Pyvis
├── pyproject.toml    # Configuração do projeto
├── requirements.txt  # Dependências Python
└── README.md         # Este arquivo
```

## 💡 Exercícios Sugeridos

1. Adicione mais alunos ao grafo
2. Crie diferentes tipos de relações (colegas de trabalho, família)
3. Personalize as cores dos nós
4. Adicione pesos nas arestas (força da amizade)
5. Encontre o caminho entre dois alunos

## 🤝 Contribuindo

Sinta-se livre para experimentar e modificar o código!

## 📝 Licença

Material educacional livre para uso em sala de aula.
