# 👨‍🏫 Instruções para o Professor

## 📤 Como Compartilhar este Projeto com os Alunos

### **Método 1: GitHub (RECOMENDADO)** ⭐

Esta é a melhor opção para ensinar boas práticas de programação!

#### Passo a passo:

1. **Criar repositório no GitHub**
   - Acesse [github.com](https://github.com)
   - Clique em "New repository"
   - Nome sugerido: `aula-grafos-python`
   - Deixe como **público** (ou privado se preferir)
   - **NÃO** marque "Initialize with README" (já temos um)

2. **Fazer o primeiro commit e push**
   ```bash
   # No terminal, dentro da pasta do projeto:
   git add .
   git commit -m "Aula inicial: Introdução a Grafos com Python"
   
   # Substituir SEU_USUARIO pelo seu username do GitHub
   git remote add origin https://github.com/SEU_USUARIO/aula-grafos-python.git
   git branch -M main
   git push -u origin main
   ```

3. **Compartilhar com os alunos**
   - Envie o link: `https://github.com/SEU_USUARIO/aula-grafos-python`
   - Os alunos podem clonar: `git clone https://github.com/SEU_USUARIO/aula-grafos-python.git`

**Vantagens:**
- ✅ Ensina Git e GitHub (habilidades essenciais!)
- ✅ Alunos podem fazer fork e experimentar
- ✅ Fácil atualizar e corrigir bugs
- ✅ Histórico completo de mudanças
- ✅ Os alunos podem contribuir com Pull Requests

---

### **Método 2: Google Drive / OneDrive** 📁

Para alunos que ainda não conhecem Git:

```bash
# Criar arquivo ZIP (sem a pasta .venv)
cd /Users/pharmabio/Code/python/aulas
zip -r grafos-aula.zip grafos -x "grafos/.venv/*" "grafos/.git/*" "grafos/__pycache__/*" "grafos/*.html"
```

Depois faça upload no Google Drive e compartilhe o link com permissão de visualização.

**Vantagens:**
- ✅ Simples e rápido
- ✅ Não requer conhecimento de Git
- ❌ Difícil atualizar
- ❌ Não ensina controle de versão

---

### **Método 3: Google Colab** ☁️

Para aulas sem necessidade de instalação:

1. Crie um notebook no Google Colab
2. Cole o código dos arquivos Python
3. Adicione células explicativas em Markdown
4. Compartilhe o link do Colab

**Vantagens:**
- ✅ Não precisa instalar nada
- ✅ Roda no navegador
- ✅ Ótimo para demonstrações rápidas
- ❌ Limitado para projetos maiores

---

### **Método 4: Replit** 🔄

Ambiente de desenvolvimento online completo:

1. Acesse [replit.com](https://replit.com)
2. Crie um novo Repl Python
3. Faça upload dos arquivos
4. Configure as dependências no `pyproject.toml`
5. Compartilhe o link do Repl

**Vantagens:**
- ✅ IDE completa no navegador
- ✅ Alunos podem fazer fork
- ✅ Terminal integrado
- ❌ Versão gratuita tem limitações

---

## 📋 Checklist antes de Compartilhar

- [ ] README.md está completo e claro
- [ ] requirements.txt gerado (ou pyproject.toml configurado)
- [ ] .gitignore configurado (não commitar .venv, __pycache__, etc)
- [ ] Código está comentado e bem estruturado
- [ ] Exemplos funcionam corretamente
- [ ] Instruções de instalação testadas

---

## 🎓 Dicas Pedagógicas

### Para a primeira aula:
1. **Demonstração ao vivo**: Execute `versao_html.py` e mostre o resultado
2. **Explique os conceitos**: Vértices (alunos), Arestas (amizades)
3. **Exercício prático**: Peça para modificarem as relações de amizade
4. **Desafio**: Adicionar novos alunos ao grafo

### Exercícios progressivos:
1. **Básico**: Modificar os nomes e relações
2. **Intermediário**: Adicionar cores aos nós (ex: meninos/meninas)
3. **Avançado**: Implementar busca em largura/profundidade
4. **Projeto**: Modelar um problema real com grafos

---

## 🔄 Atualizando o Material

Se você usar GitHub, para atualizar:

```bash
# Fazer mudanças nos arquivos
git add .
git commit -m "Descrição da atualização"
git push

# Avisar os alunos para atualizarem:
# Eles executam: git pull
```

---

## 💬 Suporte

Se os alunos tiverem problemas:

1. **Erro de instalação**: Verificar versão do Python (>= 3.8)
2. **pyvis não funciona**: Reinstalar com `pip install --upgrade pyvis`
3. **HTML não abre**: Verificar se o arquivo foi gerado na pasta correta

Boa aula! 🎉
