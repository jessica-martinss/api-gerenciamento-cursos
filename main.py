from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import mysql.connector
from dotenv import load_dotenv
import os

load_dotenv()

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
        raise HTTPException(status_code=500, detail="Erro ao conectar ao banco de dados!")

app = FastAPI()

class Curso(BaseModel):
    nome: str = Field(min_length=2)
    linguagem: str = Field(min_length=2)
    carga_horaria: int = Field(gt=0)

@app.get('/')
def inicio():
    return {'mensagem': 'Minha primeira API está funcionando!'}

@app.post('/curso', status_code=201)
def cadastrar_curso(curso: Curso):
    conexao = conexao_banco()
    cursor = None
    try:
        cursor = conexao.cursor()
        cursor.execute(
            'INSERT INTO cursos (nome, linguagem, carga_horaria)VALUES (%s, %s, %s)',(curso.nome, curso.linguagem, curso.carga_horaria))
        conexao.commit()
        return {'mensagem': 'Curso cadastrado!'}
    finally:
        if cursor is not None:
            cursor.close()
        conexao.close()

@app.get('/cursos')
def listar_cursos():
    conexao = conexao_banco()
    cursor = None
    try:
        cursor = conexao.cursor(dictionary=True)
        cursor.execute('SELECT * FROM cursos')
        resultado = cursor.fetchall()
        return resultado
    finally:
        if cursor is not None:
            cursor.close()
        conexao.close()


@app.get('/cursos/{id}')
def buscar_cursos(id: int):
    conexao = conexao_banco()
    cursor = None
    try:
        cursor = conexao.cursor(dictionary=True)
        cursor.execute('SELECT * FROM cursos WHERE id = %s', (id,))
        resultado = cursor.fetchone()
        if resultado != None:
            return resultado
        else:
            raise HTTPException(status_code=404, detail="Curso não encontrado!")
    finally:
        if cursor is not None:
            cursor.close()
        conexao.close()

    


@app.put('/cursos/{id}')
def atualizar_curso(id: int, curso: Curso):
    conexao = conexao_banco()
    cursor = None
    try:
        cursor = conexao.cursor()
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


@app.delete('/cursos/{id}')
def deletar_curso(id: int):
    conexao = conexao_banco()
    cursor = None
    try:
        cursor = conexao.cursor()
        cursor.execute('DELETE FROM cursos WHERE id = %s', (id,))
        conexao.commit()
        alterado = cursor.rowcount
        if alterado > 0:
            return {'mensagem': 'Curso deletado com sucesso'}
        else:
            raise HTTPException(status_code=404, detail="Curso não encontrado!")
    finally:
        if cursor is not None:
            cursor.close()
        conexao.close()



