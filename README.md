# 🎓 EduCore — Plataforma Acadêmica Inteligente

## 📚 Sobre o Projeto

O EduCore é uma plataforma acadêmica desenvolvida em Django com foco em atendimento educacional inteligente, permitindo que alunos abram chamados acadêmicos e professores realizem atendimentos e respostas dentro de um ambiente organizado, moderno e funcional.

O sistema foi criado com objetivo acadêmico para aplicação prática de conceitos de Arquitetura e Projeto de Software, utilizando Design Patterns reais integrados em uma aplicação full stack.

---

# 🎯 Objetivo do Sistema

O projeto busca resolver problemas reais encontrados em ambientes educacionais, como:

- demora no suporte acadêmico
- falta de organização no atendimento
- ausência de comunicação estruturada entre alunos e professores
- dificuldade de gerenciamento de dúvidas acadêmicas

A plataforma centraliza o fluxo de atendimento através de chamados acadêmicos, dashboards e controle de usuários.

---

# 🚀 Tecnologias Utilizadas

| Tecnologia | Função |
|---|---|
| Python 3 | Linguagem principal |
| Django | Framework backend |
| SQLite | Banco de dados |
| Bootstrap 5 | Interface visual |
| HTML5 | Estrutura frontend |
| CSS3 | Estilização |
| JavaScript | Interações |
| Bootstrap Icons | Ícones do sistema |

---

# 🧠 Design Patterns Aplicados

O projeto implementa padrões de projeto reais exigidos na disciplina.

---

## ✅ Factory Pattern (Criacional)

Responsável pela criação de usuários do sistema.

### Objetivo:
Padronizar e centralizar a criação de usuários.

### Arquivo:
```text
patterns/factory.py
```

---

## ✅ Facade Pattern (Estrutural)

Centraliza o fluxo de abertura e gerenciamento de chamados.

### Objetivo:
Simplificar operações complexas do sistema.

### Arquivo:
```text
patterns/facade.py
```

---

## ✅ Observer Pattern (Comportamental)

Responsável por notificações automáticas após abertura de chamados.

### Objetivo:
Permitir comunicação automática entre componentes.

### Arquivo:
```text
patterns/observer.py
```

---

## ✅ Strategy Pattern (Comportamental)

Gerencia estratégias de prioridade dos chamados.

### Objetivo:
Permitir diferentes comportamentos de atendimento.

### Arquivo:
```text
patterns/strategy.py
```

---

# 👥 Tipos de Usuários

## 👨‍🎓 Aluno
- Abrir chamados
- Acompanhar atendimento
- Visualizar respostas
- Consultar status

---

## 👨‍🏫 Professor
- Responder chamados
- Alterar status
- Gerenciar atendimentos

---

## 👨‍💼 Administrador
- Controle completo do sistema
- Gerenciamento de usuários
- Acesso administrativo Django

---

# 📊 Funcionalidades do Sistema

✅ Login de usuários  
✅ Dashboard acadêmico  
✅ Sistema de chamados  
✅ Resposta de professores  
✅ Controle de status  
✅ Área administrativa  
✅ Interface moderna  
✅ Controle de permissões  
✅ Dashboard organizado  
✅ Arquitetura em camadas  

---

# 🏗️ Arquitetura do Projeto

O projeto segue arquitetura baseada em:

- MVC (Model View Controller)
- Organização modular
- Separação de responsabilidades
- Reutilização de código
- Baixo acoplamento

---

# 📁 Estrutura do Projeto

```text
educore/
│
├── venv/
├── manage.py
├── db.sqlite3
│
├── config/
│   ├── settings.py
│   ├── urls.py
│
├── core/
│   ├── migrations/
│   ├── templates/
│   │   └── core/
│   │       ├── base.html
│   │       ├── index.html
│   │       ├── login.html
│   │       ├── dashboard.html
│   │       ├── chamados.html
│   │       ├── lista_chamados.html
│   │       ├── professor_dashboard.html
│   │       └── responder_chamado.html
│   │
│   ├── static/
│   │   └── core/
│   │       ├── css/
│   │       ├── js/
│   │       └── img/
│   │
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│
├── patterns/
│   ├── factory.py
│   ├── facade.py
│   ├── observer.py
│   ├── strategy.py
│   └── singleton.py
```

---

# ⚙️ Como Executar o Projeto

## 1️⃣ Criar ambiente virtual

```bash
python -m venv venv
```

---

## 2️⃣ Ativar ambiente virtual

### Windows
```bash
venv\Scripts\activate
```

---

## 3️⃣ Instalar Django

```bash
pip install django
```

---

## 4️⃣ Executar migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

---

## 5️⃣ Criar superusuário

```bash
python manage.py createsuperuser
```

---

## 6️⃣ Rodar servidor

```bash
python manage.py runserver
```

---

# 🌐 Acesso ao Sistema

## Página principal
```text
http://127.0.0.1:8000
```

---

## Administração Django
```text
http://127.0.0.1:8000/admin
```

---

# 🎨 Interface do Sistema

O sistema possui:

- dashboard moderno
- navbar profissional
- cards informativos
- páginas organizadas
- sistema acadêmico visual
- layout responsivo

---

# 📌 Objetivo Acadêmico

Este projeto foi desenvolvido para aplicação prática da disciplina de Arquitetura e Projeto de Software, demonstrando:

- aplicação de Design Patterns
- organização arquitetural
- integração frontend/backend
- autenticação
- CRUD completo
- gerenciamento de usuários
- boas práticas de desenvolvimento

---

# 👨‍💻 Informações Acadêmicas

## 👨‍🎓 Aluno
Thiago Marinho da Silva

## 🆔 Matrícula
202322140

## 👨‍🏫 Professor
Márcio Garrido

## 📚 Disciplina
Arquitetura e Projeto de Software

---

# 🚀 Considerações Finais

O EduCore demonstra como padrões de projeto podem ser aplicados em sistemas reais, tornando o software mais organizado, reutilizável, escalável e de fácil manutenção.

Além disso, o projeto integra backend, frontend, autenticação, gerenciamento de usuários e fluxo acadêmico completo em uma única aplicação funcional.

---
```