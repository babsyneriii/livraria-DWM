# Bookstore — Aplicação Web em Django

Aplicação web de livraria desenvolvida no âmbito da unidade curricular de **Desenvolvimento Web e Mobile**, construída com **Django 5.2**, **PostgreSQL**, **Bootstrap** e **Docker Compose**.

## Funcionalidades Implementadas

- **Autenticação e Registo de Utilizadores:** Gestão de contas com `django-allauth` (login, logout, registo por e-mail e proteção de rotas com `LoginRequiredMixin`).
- **Controlo de Permissões:** Acesso à página de detalhe dos livros protegido pela permissão personalizada `books.special_status`.
- **Catálogo de Livros (`Book`, `Author`, `Category`):**
  - Relação *muitos-para-muitos* (`ManyToManyField`) entre livros e autores.
  - Relação *um-para-muitos* (`ForeignKey`) entre categorias e livros, com filtragem rápida por categoria no catálogo.
  - Suporte para upload e geração de capas de livros com `Pillow`.
- **Sistema de Avaliações (`Review`):**
  - Classificação de **1 a 5 estrelas** e comentário escrito diretamente na página do livro.
  - Cálculo automático da média de classificações (`average_rating`).
  - Restrição de integridade (`UniqueConstraint`) garantindo apenas uma avaliação por utilizador em cada livro (com possibilidade de edição).
- **Pesquisa Dinâmica:** Pesquisa insensível a maiúsculas/minúsculas (`icontains`) com `Q` objects por título, nome do autor ou categoria.
- **Interface Responsiva:** Layout em grelha de cartões inspirado em livrarias online (Wook).
- **Testes Automatizados:** Suite de 20 testes unitários cobrindo modelos, restrições de base de dados, vistas, permissões e pesquisa.

## Tecnologias Utilizadas

- Python 3.12 & Django 5.2
- PostgreSQL 14
- Docker & Docker Compose
- Bootstrap & `django-crispy-forms`
- `django-allauth`
- `Pillow`

## Como Executar o Projeto

1. **Clonar o repositório e entrar na pasta do projeto:**
   ```bash
   git clone https://github.com/babsyneriii/livraria-DWM.git
   cd books
   ```

2. **Construir e iniciar os contentores Docker:**
   ```bash
   docker compose up -d --build
   ```

3. **Aplicar as migrações da base de dados:**
   ```bash
   docker compose exec web python manage.py migrate
   ```

4. **Povoar a base de dados com dados iniciais (categorias, autores, 9 livros com capas e avaliações):**
   ```bash
   docker compose exec web python manage.py seed_books
   ```

5. **Aceder à aplicação:**
   - **Loja / Catálogo:** `http://127.0.0.1:8001/`
   - **Painel de Administração:** `http://127.0.0.1:8001/admin/`

## Utilizadores de Teste

O comando `seed_books` cria automaticamente duas contas de leitor com a permissão `books.special_status` atribuída:

| Utilizador | E-mail | Password |
| :--- | :--- | :--- |
| `leitor1` | `leitor1@bookstore.pt` | `Teste1234!` |
| `leitor2` | `leitor2@bookstore.pt` | `Teste1234!` |

*(Para aceder ao painel `/admin/`, cria um superutilizador com `docker compose exec web python manage.py createsuperuser`.)*

## Executar os Testes

```bash
docker compose exec web python manage.py test
```
