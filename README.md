# Sistema de Reservas de Tênis

## Descrição do Projeto

Este é um sistema web desenvolvido em Django para gerenciamento de reservas de quadras de tênis. O sistema permite que usuários façam reservas de quadras disponíveis e que administradores gerenciem as quadras e visualizem todas as reservas.

## Funcionalidades

### Para Usuários Comuns
- **Cadastro e Login**: Sistema de autenticação completo
- **Visualizar Quadras**: Lista todas as quadras disponíveis
- **Fazer Reservas**: Criar novas reservas de quadras
- **Gerenciar Reservas**: Visualizar, editar e excluir suas próprias reservas
- **Histórico**: Acompanhar todas as suas reservas

### Para Administradores
- **Gerenciar Quadras**: Criar, editar e excluir quadras
- **Visualizar Todas as Reservas**: Acesso completo ao sistema
- **Horários de Funcionamento**: Definir horários de funcionamento das quadras
- **Controle de Conflitos**: Sistema automático de verificação de conflitos

### O que funciona e o que não funciona
Todas as funcionalidades presentes no site funcionam, mas algumas funcionalidades e validações foram deixadas de fora:
- Alteração de senha
- Limite de 1h por reserva, e de uma reserva por dia
- O usuário não toma erro ao tentar reservar numa data anterior ao dia atual

## Tecnologias Utilizadas

- **Backend**: Django 5.2.7
- **Frontend**: HTML5, CSS3
- **Banco de Dados**: SQLite
- **Autenticação**: Sistema nativo do Django

## Estrutura do Projeto

```
tenis_reservas/
├── reservas/                 # App principal
│   ├── models.py            # Modelos de dados
│   ├── views.py             # Lógicas de negócio
│   ├── forms.py             # Formulários
│   ├── urls.py              # Rotas da aplicação
│   ├── admin.py             # Interface administrativa
│   └── templates/           # Templates HTML
│       ├── base.html        # Template base
│       ├── home.html        # Página inicial
│       ├── quadra/          # Templates de quadras
│       └── reserva/         # Templates de reservas
├── static/css/              # Arquivos CSS
├── templates/               # Templates globais
└── tenis_reservas/          # Configurações do projeto
```

## Manual do Usuário

### 1. Acesso ao Sistema

#### Primeiro Acesso
1. Acesse a página inicial do sistema
2. Clique em "Cadastrar" no menu superior
3. Preencha o formulário com seus dados:
   - Nome de usuário
   - Nome completo
   - E-mail
   - Senha (confirmar)
4. Clique em "Cadastrar" para criar sua conta

#### Login
1. Clique em "Entrar" no menu superior
2. Digite seu nome de usuário e senha
3. Clique em "Entrar"

### 2. Navegação no Sistema

#### Menu Principal
- **Home**: Página inicial com informações do sistema
- **Quadras**: Lista todas as quadras disponíveis
- **Minhas Reservas**: Suas reservas pessoais
- **Sair**: Logout do sistema

### 3. Gerenciando Reservas

#### Criar Nova Reserva
1. Acesse "Minhas Reservas" ou clique em "Nova Reserva"
2. Preencha o formulário:
   - **Quadra**: Selecione a quadra desejada
   - **Data**: Escolha a data da reserva
   - **Hora Início**: Horário de início
   - **Hora Fim**: Horário de término
3. Clique em "Salvar Reserva"

#### Editar Reserva
1. Na lista de suas reservas, clique em "Editar"
2. Modifique os dados necessários
3. Clique em "Salvar Reserva"

#### Excluir Reserva
1. Na lista de suas reservas, clique em "Excluir"
2. Confirme a exclusão clicando em "Confirmar"

### 4. Visualizando Quadras

#### Lista de Quadras
- Acesse "Quadras" no menu
- Visualize todas as quadras disponíveis
- Informações exibidas:
  - Nome da quadra
  - Horário de funcionamento

### 5. Funcionalidades Administrativas

#### Gerenciar Quadras (Apenas Administradores)
1. Acesse "Quadras" no menu
2. Clique em "Nova Quadra" para criar
3. Preencha:
   - Nome da quadra
   - Horário de funcionamento (ex: 06:00 às 22:00)
4. Clique em "Salvar"

#### Editar Quadra
1. Na lista de quadras, clique em "Editar"
2. Modifique os dados
3. Clique em "Salvar"

#### Excluir Quadra
1. Na lista de quadras, clique em "Excluir"
2. Confirme a exclusão

## Regras de Negócio

### Reservas
- **Conflitos**: O sistema impede reservas em horários já ocupados
- **Validação**: Hora de fim deve ser maior que hora de início
- **Status**: Reservas podem ser ativas ou canceladas
- **Propriedade**: Usuários só podem editar/excluir suas próprias reservas

### Quadras
- **Nome único**: Cada quadra deve ter um nome único
- **Horários**: Podem ter horários de funcionamento definidos

### Usuários
- **Autenticação**: Sistema de login/logout
- **Permissões**: Administradores têm acesso total
- **Dados pessoais**: Nome, sobrenome e e-mail obrigatórios

## Instalação e Configuração

### Opção 1: Usando Docker (Recomendado)

#### Pré-requisitos
- Docker instalado na máquina
- Docker Desktop (Windows/Mac) ou Docker Engine (Linux)

#### Instalação com Docker
1. Clone o repositório ou baixe o projeto
2. Navegue até a pasta do projeto:
   ```bash
   cd trab1-reservas-tenis
   ```
3. Construa a imagem Docker:
   ```bash
   docker build -t trab1-reservas-tenis:latest .
   ```
4. Execute o container:
   ```bash
   docker run -p 8000:8000 trab1-reservas-tenis:latest
   ```

#### Acesso
- **Sistema**: http://localhost:8000
- **Admin**: http://localhost:8000/admin

#### Admin User
- **Login**: admin
- **Senha**: admin123

Para testar a view do user comum, crie uma conta nova em "Criar Conta", na página inicial.

#### Acesso
- **Sistema**: http://127.0.0.1:8000
- **Admin**: http://127.0.0.1:8000/admin