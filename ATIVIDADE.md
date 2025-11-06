# 📝 Atividade: Introdução a Grafos com Python

## 🎯 Objetivo
Aprender os conceitos básicos de grafos através da modelagem de relações de amizade.

## 📚 O que você vai aprender
- Conceito de vértices (nós) e arestas
- Representação de grafos em Python
- Visualização de grafos
- Bibliotecas NetworkX e Pyvis

## ✅ Tarefas

### Parte 1: Entendendo o código (30 min)
1. Execute `main.py` e observe a saída no terminal
2. Execute `versao_html.py` e abra o arquivo `amizades.html` no navegador
3. Responda no arquivo `RESPOSTAS.md`:
   - Quantos vértices (alunos) tem o grafo?
   - Quantas arestas (amizades) existem?
   - Qual aluno tem mais amigos?

### Parte 2: Modificando o grafo (45 min)
4. Adicione você e mais 3 colegas da sua turma ao grafo
5. Crie pelo menos 4 novas relações de amizade
6. Execute novamente e observe as mudanças

### Parte 3: Personalizando (30 min)
7. Mude as cores dos nós para diferenciar meninos e meninas
8. Aumente o tamanho do grafo (height e width)
9. Experimente adicionar títulos aos nós (com `title` parameter)

### 🌟 Desafio Extra (Opcional)
- Adicione pesos nas arestas representando "força da amizade" (1-10)
- Crie um segundo grafo representando outra relação (colegas de grupo, vizinhos, etc)
- Pesquise e implemente uma função que encontra o "caminho" entre dois alunos

## 📤 Como Entregar
1. Commit suas mudanças: `git add . && git commit -m "Atividade concluída"`
2. Push para o GitHub: `git push`
3. Preencha o arquivo `RESPOSTAS.md`

## ⏰ Prazo
**Data de entrega:** [PROFESSOR: defina a data aqui]

## 📊 Critérios de Avaliação
- ✅ Código executa sem erros (40%)
- ✅ Tarefas 1-6 completas (40%)
- ✅ Personalização criativa (20%)
- 🌟 Desafio extra (+10% bônus)

## 💡 Dicas
- Leia os comentários no código!
- Consulte o `README.md` se tiver dúvidas de instalação
- Peça ajuda aos colegas ou professor
- Documente seu código com comentários

## 🆘 Problemas Comuns

**Erro ao instalar dependências?**
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

**HTML não abre?**
- Verifique se o arquivo `amizades.html` foi criado
- Tente abrir diretamente pelo navegador

**Erro "AttributeError: 'NoneType'"?**
- Use `net.write_html()` ao invés de `net.show()`

Boa sorte! 🚀
