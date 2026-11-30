# API de Gerenciamento de Cursos
<p align="center">
  <img src="https://img.shields.io/badge/Python-Development-E879B9?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/FastAPI-API-E879B9?style=for-the-badge&logo=fastapi&logoColor=white" />
  <img src="https://img.shields.io/badge/MySQL-Database-E879B9?style=for-the-badge&logo=mysql&logoColor=white" />
</p>

Minha primeira API REST desenvolvida com Python, FastAPI e MySQL.

## Sobre o projeto

Este projeto foi desenvolvido como parte do meu processo de aprendizagem em desenvolvimento Back-end. É minha primeira API, criada com o objetivo de aprender na prática como funciona uma API REST e como ela pode se comunicar com um banco de dados.

O desenvolvimento aconteceu passo a passo, com orientação do ChatGPT, buscando compreender os conceitos e a função de cada implementação, em vez de apenas reproduzir códigos prontos.

Durante o projeto, pude aprender e praticar conceitos como:

- Criação de APIs com FastAPI.
- Métodos HTTP: GET, POST, PUT e DELETE.
- Validação de dados com Pydantic.
- Integração com banco de dados MySQL.
- Operações CRUD.
- Tratamento de erros e códigos de status HTTP.
- Uso de variáveis de ambiente para proteger credenciais.
- Organização de dependências com requirements.txt.
- Controle de versão com Git e GitHub.

## Tecnologias utilizadas

- Python
- FastAPI
- MySQL
- MySQL Connector
- Pydantic
- Python-dotenv
- Git e GitHub

## Funcionalidades

| Método | Endpoint | Descrição |
|---|---|---|
| GET | `/` | Mensagem inicial da API |
| POST | `/curso` | Cadastrar um curso |
| GET | `/cursos` | Listar todos os cursos |
| GET | `/cursos/{id}` | Buscar curso por ID |
| PUT | `/cursos/{id}` | Atualizar um curso |
| DELETE | `/cursos/{id}` | Excluir um curso |

## Como executar o projeto

### 1. Clonar o repositório

```bash
git clone https://github.com/jessica-martinss/api-gerenciamento-cursos.git
```

### 2. Entrar na pasta do projeto

```bash
cd api-gerenciamento-cursos
```

### 3. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 4. Configurar o banco de dados

Crie um banco de dados MySQL chamado `minha_api` e execute:

```sql
CREATE TABLE cursos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    linguagem VARCHAR(50) NOT NULL,
    carga_horaria INT NOT NULL
);
```

### 5. Configurar as variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto, utilizando o `.env.example` como modelo.

Preencha com as informações da sua conexão MySQL:

```env
DB_HOST=localhost
DB_USER=seu_usuario
DB_PASSWORD=sua_senha
DB_NAME=minha_api
```

**Importante:** o arquivo `.env` contém informações privadas e não deve ser enviado ao GitHub.

### 6. Executar a API

```bash
fastapi dev main.py
```

### 7. Acessar a documentação

Com a API em execução, acesse:

http://127.0.0.1:8000/docs

A documentação interativa permite testar os endpoints diretamente pelo navegador.

## Aprendizados
Este projeto representa meu primeiro contato prático com a criação de uma API REST integrada a um banco de dados.

Foi uma experiência importante para desenvolver minha lógica, aprender a trabalhar com requisições HTTP, compreender operações no banco de dados e conhecer práticas de organização e segurança em projetos Back-end.

**Este é o início da minha jornada no desenvolvimento de software e dos projetos que ainda pretendo construir.**
<p align="center">
  <img src="https://img.shields.io/badge/Feito_com-dedicação_e_aprendizado-E879B9?style=for-the-badge" />
</p>

<p align="center">🎀 Obrigada por visitar meu projeto! 🎀</p>
