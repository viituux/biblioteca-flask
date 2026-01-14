# 📚 Minha Biblioteca Pessoal

Sistema web simples para gerenciamento de leitura, desenvolvido como projeto de portfólio para o curso de Análise e Desenvolvimento de Sistemas (ADS). O objetivo é aplicar conceitos de CRUD (Create, Read, Update, Delete) utilizando Python e Framework Flask.

## 🚀 Funcionalidades

O sistema permite o controle completo dos livros lidos:

* **Cadastrar:** Adicionar novos livros com Título, Autor, Nota e Comentários pessoais.
* **Listar:** Visualizar todos os livros salvos em uma tabela organizada.
* **Editar:** Atualizar informações de um livro caso tenha errado algo ou mudado de opinião sobre a nota.
* **Excluir:** Remover livros da lista.

## 🛠️ Tecnologias Utilizadas

* **Python 3:** Linguagem principal do backend.
* **Flask:** Microframework web para criar as rotas e gerenciar a aplicação.
* **SQLAlchemy:** ORM (Object-Relational Mapping) para gerenciar o banco de dados SQL com código Python.
* **SQLite:** Banco de dados leve e local (arquivo `biblioteca.db`).
* **Bootstrap 5:** Framework CSS para estilização responsiva e componentes visuais (Tabelas, Cards, Botões).
* **HTML5 / Jinja2:** Estrutura das páginas e templates dinâmicos.

## 📦 Como rodar o projeto localmente

1.  **Clone o repositório:**
    ```bash
    git clone [https://github.com/viituux/biblioteca-flask.git](https://github.com/viituux/biblioteca-flask.git)
    ```

2.  **Entre na pasta do projeto:**
    ```bash
    cd biblioteca-flask
    ```

3.  **Instale as dependências (se necessário):**
    ```bash
    pip install flask flask_sqlalchemy
    ```

4.  **Execute a aplicação:**
    ```bash
    python app.py
    ```

5.  **Acesse no navegador:**
    O projeto estará rodando em `http://127.0.0.1:5000`

---
Desenvolvido por **João** 🎓
