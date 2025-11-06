# 🎓 Guia Rápido: GitHub Classroom

## 📋 Passo a Passo Completo

### 1. Criar Organização (5 min)
1. Acesse: https://github.com/organizations/plan
2. "Create a free organization"
3. Nome: `aulas-programacao-2025` (ou similar)
4. Email de contato: seu email
5. ✅ Marque "This organization belongs to: My personal account" 
6. ✅ Marque "Education" como tipo

### 2. Ativar GitHub Education (uma vez só)
1. Acesse: https://education.github.com/benefits
2. "Get benefits"
3. Preencha com dados da sua escola/instituição
4. Aguarde aprovação (geralmente 1-3 dias)
   - *Você pode começar a usar antes da aprovação!*

### 3. Criar seu Classroom (5 min)
1. Acesse: https://classroom.github.com
2. "New classroom"
3. Escolha a organização que criou
4. Nome do classroom: "Introdução a Grafos - 2025"
5. Adicione TAs (Teaching Assistants) se tiver

### 4. Fazer Upload do Repositório Template (10 min)

**Primeiro, suba seu código para o GitHub:**

```bash
# No terminal, na pasta do projeto:
cd /Users/pharmabio/Code/python/aulas/grafos

# Inicializar e fazer commit
git add .
git commit -m "Template inicial - Atividade de Grafos"

# Criar repositório no GitHub manualmente:
# Vá em github.com/SEU_USUARIO e crie "template-grafos"
# Marque como TEMPLATE REPOSITORY

# Fazer push
git remote add origin https://github.com/SEU_USUARIO/template-grafos.git
git push -u origin main
```

**Importante:** No GitHub, vá em Settings → marque "✅ Template repository"

### 5. Criar Assignment (10 min)

No GitHub Classroom:

1. "New assignment"
2. Nome: "Atividade 01 - Introdução a Grafos"
3. Deadline: [defina a data]
4. ✅ Individual assignment (ou Group se preferir)
5. ✅ Grant students admin access
6. Repository visibility: **Private** (recomendado)
7. Template repository: escolha `SEU_USUARIO/template-grafos`
8. ✅ Enable feedback pull requests (opcional mas útil!)
9. Autograding: pode configurar depois
10. "Create assignment"

### 6. Compartilhar com Alunos

O Classroom vai gerar um link tipo:
```
https://classroom.github.com/a/ABC123XYZ
```

**Envie este link para seus alunos!**

Quando eles clicarem:
- ✅ Cria automaticamente um repositório para cada um
- ✅ Com todo seu código template
- ✅ Privado (só você e o aluno veem)
- ✅ Pronto para trabalhar!

### 7. Acompanhar Progresso

No GitHub Classroom você vê:
- ✅ Quem aceitou a atividade
- ✅ Quem já fez commits
- ✅ Quem terminou (se configurar autograding)
- ✅ Pode comentar no código de cada aluno

---

## 🤖 Autograding (Opcional mas MUITO LEGAL)

Configure testes automáticos que rodam quando o aluno faz push:

1. No assignment, "Edit" → "Autograding"
2. "Add test"
3. Tipos de teste:
   - **Run command**: `python versao_html.py`
   - **Check file exists**: `amizades.html`
4. Pontos: defina quanto vale

Exemplo de configuração:
```
Teste 1: "Script executa sem erros"
- Comando: python versao_html.py
- Pontos: 40

Teste 2: "HTML foi gerado"  
- Check file: amizades.html
- Pontos: 30

Teste 3: "Adicionou pelo menos 4 alunos"
- Comando: python -c "exec(open('versao_html.py').read()); assert len(alunos) >= 11"
- Pontos: 30
```

---

## 📊 Fluxo do Aluno

1. Aluno clica no link que você enviou
2. GitHub cria repositório: `atividade-01-grafos-USERNAME`
3. Aluno clona: `git clone URL_DO_REPOSITORIO`
4. Faz a atividade
5. `git add . && git commit -m "Completei a atividade"`
6. `git push`
7. Você vê o código e pode comentar/corrigir
8. **(Se tiver autograding)** Nota aparece automaticamente! 🎉

---

## 🎯 Vantagens do GitHub Classroom

✅ **Zero configuração para alunos** - só clicar no link  
✅ **Repositórios privados** - trabalho individual preservado  
✅ **Correção inline** - comenta direto no código  
✅ **Histórico completo** - vê todo o processo do aluno  
✅ **Autograding** - testes automáticos  
✅ **Feedback pull requests** - espaço para revisão  
✅ **Escalável** - funciona para 5 ou 500 alunos  
✅ **Portfolio** - alunos constroem histórico no GitHub  

---

## 📝 Checklist Rápido

- [ ] Criar organização no GitHub
- [ ] Criar classroom
- [ ] Fazer commit do código local
- [ ] Criar repositório template no GitHub
- [ ] Marcar como "Template repository"
- [ ] Criar assignment no Classroom
- [ ] Copiar link do assignment
- [ ] Enviar link para os alunos
- [ ] (Opcional) Configurar autograding
- [ ] (Opcional) Criar rubrica de avaliação

---

## 🆘 Problemas Comuns

**"Não consigo criar organização"**
- Use uma conta pessoal do GitHub (não institucional)

**"Alunos não têm conta GitHub"**
- Peça para criarem (gratuito)
- Explique que é importante para o currículo deles!

**"Quero que trabalhem em duplas"**
- Ao criar assignment, escolha "Group assignment"
- Defina tamanho máximo do grupo

**"Como vejo o código dos alunos?"**
- No Classroom → clique no assignment → vê lista de repos
- Ou acesse a organização no GitHub

---

## 🎓 Dica Extra: Roster

Importe sua lista de alunos:
1. Classroom → Settings → Roster
2. Upload CSV com: identifier, name
3. Alunos se conectam ao aceitar a atividade

Isso ajuda a associar usernames do GitHub com nomes reais!

---

**Pronto! Seu classroom está configurado! 🚀**

Qualquer dúvida, a documentação oficial é excelente:
https://docs.github.com/en/education/manage-coursework-with-github-classroom
