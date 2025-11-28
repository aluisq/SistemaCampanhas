# 📧 Sistema de Gestão de Campanhas - UniPubli

Sistema web desenvolvido em Django para gerenciamento de campanhas de comunicação (E-mail e SMS) com agendamento automático e controle de publicações.

## 📋 Sobre o Projeto

O **UniPubli** é uma plataforma que permite criar, gerenciar e automatizar campanhas de comunicação com os seguintes recursos:

- ✅ Criação de campanhas com diferentes frequências (imediata, diária, semanal, mensal)
- ✅ Publicações via E-mail e SMS
- ✅ Filtros de destinatários (SQL ou Planilha)
- ✅ Controle de status (Pendente, Ativa, Pausada, Concluída, Cancelada)
- ✅ Histórico de execução
- ✅ Auditoria completa (quem criou/modificou e quando)
- ✅ Interface responsiva com Bootstrap

## 🛠️ Tecnologias Utilizadas

- **Backend**: Python 3.9+ / Django 4.2
- **Banco de Dados**: SQLite (desenvolvimento)
- **Frontend**: HTML5, CSS3, Bootstrap 5
- **Ícones**: Bootstrap Icons

## 📁 Estrutura do Projeto

```
UniPubli/
├── campanhas_app/          # Projeto Django principal
│   ├── campanhas_app/      # Configurações do projeto
│   ├── core/               # App principal
│   │   ├── models.py       # Modelos (Campanha, Publicação, FiltroFonte, etc.)
│   │   ├── views.py        # Views e lógica de negócio
│   │   ├── forms.py        # Formulários
│   │   ├── urls.py         # Rotas
│   │   └── templates/      # Templates HTML
│   ├── media/              # Arquivos de upload
│   ├── static/             # Arquivos estáticos
│   └── manage.py           # Gerenciador Django
├── venv/                   # Ambiente virtual Python
├── .gitignore              # Arquivos ignorados pelo Git
└── README.md               # Este arquivo
```

## 🚀 Como Executar o Projeto

### Pré-requisitos

- Python 3.9 ou superior
- pip (gerenciador de pacotes Python)

### 1️⃣ Clone o Repositório

```bash
git clone https://github.com/seu-usuario/UniPubli.git
cd UniPubli
```

### 2️⃣ Crie e Ative o Ambiente Virtual

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3️⃣ Instale as Dependências

```bash
pip install django pillow
```

### 4️⃣ Configure o Banco de Dados

```bash
cd campanhas_app
python manage.py migrate
```

### 5️⃣ Crie um Superusuário

```bash
python manage.py createsuperuser
```

Siga as instruções para criar seu usuário administrador.

### 6️⃣ Execute o Servidor de Desenvolvimento

```bash
python manage.py runserver
```

O sistema estará disponível em: **http://127.0.0.1:8000/**

## 👤 Acesso ao Sistema

### Usuário de Teste (já criado)
- **Usuário**: `admin`
- **Senha**: `admin123`

> ⚠️ **Importante**: Altere a senha padrão em produção!

## 📚 Funcionalidades Principais

### 1. Gestão de Campanhas
- Criar campanhas com nome, assunto, datas e frequência
- Ativar/Pausar campanhas
- Visualizar progresso e histórico de execução
- Editar campanhas (apenas se não estiverem ativas)

### 2. Publicações
- Adicionar publicações de E-mail e SMS às campanhas
- Anexar imagens e links (E-mail)
- Ativar/Desativar publicações individualmente

### 3. Filtros de Destinatários
- Criar filtros reutilizáveis
- Suporte para consultas SQL em bancos de dados
- Upload de planilhas Excel/CSV

### 4. Histórico e Auditoria
- Registro completo de execuções
- Rastreamento de criação e modificação
- Logs de sucesso/falha

## 🗂️ Modelos de Dados

### Campanha
- Nome, assunto, datas (início/fim)
- Frequência (imediata, diária, semanal, mensal)
- Status (pendente, ativa, pausada, concluída, cancelada)

### Publicação
- Tipo (E-mail ou SMS)
- Conteúdo da mensagem
- Filtro de destinatários
- Imagem e link (opcional para E-mail)

### FiltroFonte
- Nome e descrição
- Tipo (SQL ou Planilha)
- Configurações de conexão (para SQL)
- Arquivo (para Planilha)

### HistoricoExecucao
- Data de execução
- Status (sucesso, falha, pendente, processando)
- Detalhes e logs

## 🔐 Segurança

- Sistema de autenticação Django integrado
- Auditoria automática de criação/modificação
- Proteção contra exclusão de filtros em uso
- Validações de negócio (ex: não editar campanha ativa)

## 🎨 Interface

O sistema utiliza Bootstrap 5 com tema personalizado, incluindo:
- Design responsivo
- Badges coloridos para status
- Ícones Bootstrap Icons
- Formulários estilizados
- Tabelas interativas

## 📝 Rotas Principais

```
/                           # Página inicial
/campanhas/                 # Lista de campanhas
/campanhas/nova/            # Criar campanha
/campanhas/<id>/            # Detalhes da campanha
/campanhas/<id>/editar/     # Editar campanha
/campanhas/<id>/ativar/     # Ativar campanha
/campanhas/<id>/pausar/     # Pausar campanha
/filtros/                   # Lista de filtros
/historico/                 # Histórico de execuções
/admin/                     # Painel administrativo Django
```

## 🧪 Desenvolvimento

### Executar Migrações
```bash
python manage.py makemigrations
python manage.py migrate
```

### Criar App Django
```bash
python manage.py startapp nome_do_app
```

### Coletar Arquivos Estáticos
```bash
python manage.py collectstatic
```

## 📦 Dependências

- `Django==4.2.26` - Framework web
- `Pillow` - Processamento de imagens

## 🤝 Contribuindo

1. Faça um fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/MinhaFeature`)
3. Commit suas mudanças (`git commit -m 'Adiciona MinhaFeature'`)
4. Push para a branch (`git push origin feature/MinhaFeature`)
5. Abra um Pull Request

## 📄 Licença

Este projeto é de uso interno.

## 👨‍💻 Autor

Desenvolvido para gestão de campanhas de comunicação.

## 📞 Suporte

Para dúvidas ou problemas, entre em contato com a equipe de desenvolvimento.

---

**Versão**: 1.0.0  
**Última atualização**: Novembro 2025
