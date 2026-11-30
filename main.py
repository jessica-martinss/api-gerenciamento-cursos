from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import mysql.connector
from dotenv import load_dotenv
import os

# Carrega as variáveis de ambiente do arquivo .env
load_dotenv()

# Função responsável por estabelecer a conexão com o banco de dados MySQL
def conexao_banco():
    try:
        conexao = mysql.connector.connect(
            host=os.getenv('DB_HOST'),
            user=os.getenv('DB_USER'),
            password=os.getenv('DB_PASSWORD'),
            database=os.getenv('DB_NAME')
        )
        return conexao
    except mysql.connector.Error:
        # Retorna erro caso não seja possível conectar ao banco
        raise HTTPException(status_code=500, detail="Erro ao conectar ao banco de dados!")

app = FastAPI() # Inicializa a aplicação FastAPI

# Define os campos e as validações dos dados de um curso
class Curso(BaseModel):
    nome: str = Field(min_length=2)
    linguagem: str = Field(min_length=2)
    carga_horaria: int = Field(gt=0)

# Rota inicial da API
@app.get('/')
def inicio():
    return {'mensagem': 'Minha primeira API está funcionando!'}

# Cadastra um novo curso no banco de dados
@app.post('/curso', status_code=201)
def cadastrar_curso(curso: Curso):
    conexao = conexao_banco()
    cursor = None # Inicializa o cursor para verificar se ele foi criado antes de fechá-lo
    try:
        cursor = conexao.cursor()
        cursor.execute(
            'INSERT INTO cursos (nome, linguagem, carga_horaria)VALUES (%s, %s, %s)',(curso.nome, curso.linguagem, curso.carga_horaria))
        conexao.commit() # Confirma as alterações
        return {'mensagem': 'Curso cadastrado!'}
    finally:
        # Fecha o cursor e a conexão com o banco
        if cursor is not None:
            cursor.close()
        conexao.close()


# Lista todos os cursos cadastrados
@app.get('/cursos')
def listar_cursos():
    conexao = conexao_banco()
    cursor = None
    try:
        cursor = conexao.cursor(dictionary=True)
        cursor.execute('SELECT * FROM cursos')
        resultado = cursor.fetchall() # Recupera todos os registros encontrados
        return resultado
    finally:
        if cursor is not None:
            cursor.close()
        conexao.close()


# Busca um curso pelo seu ID
@app.get('/cursos/{id}')
def buscar_cursos(id: int):
    conexao = conexao_banco()
    cursor = None
    try:
        cursor = conexao.cursor(dictionary=True)
        cursor.execute('SELECT * FROM cursos WHERE id = %s', (id,))
        resultado = cursor.fetchone() # Recupera o primeiro registro encontrado
        if resultado != None: # Verifica se o curso foi encontrado
            return resultado
        else:
            raise HTTPException(status_code=404, detail="Curso não encontrado!")
    finally:
        if cursor is not None:
            cursor.close()
        conexao.close()


# Atualiza os dados de um curso existente
@app.put('/cursos/{id}')
def atualizar_curso(id: int, curso: Curso):
    conexao = conexao_banco()
    cursor = None
    try:
        cursor = conexao.cursor()
        # Verifica se o curso existe antes de atualizar
        cursor.execute('SELECT * FROM cursos WHERE id = %s', (id,))
        resultado = cursor.fetchone()
        if resultado != None:
            cursor.execute('UPDATE cursos SET nome = %s, linguagem = %s,carga_horaria = %s WHERE id = %s', (curso.nome, curso.linguagem, curso.carga_horaria, id))
            conexao.commit()
            return {'mensagem': 'Curso atualizado!'}
        else:
            raise HTTPException(status_code=404, detail="Curso não encontrado!")
    finally:
        if cursor is not None:
            cursor.close()
        conexao.close()


# Exclui um curso pelo seu ID
@app.delete('/cursos/{id}')
def deletar_curso(id: int):
    conexao = conexao_banco()
    cursor = None
    try:
        cursor = conexao.cursor()
        cursor.execute('DELETE FROM cursos WHERE id = %s', (id,))
        conexao.commit()
        # Verifica quantas linhas foram excluídas
        alterado = cursor.rowcount
        if alterado > 0:
            return {'mensagem': 'Curso deletado com sucesso'}
        else:
            raise HTTPException(status_code=404, detail="Curso não encontrado!")
    finally:
        if cursor is not None:
            cursor.close()
        conexao.close()



