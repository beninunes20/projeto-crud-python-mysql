import os 

import pymysql
import pymysql.cursors
import dotenv

TABLE_NAME = 'customers'

dotenv.load_dotenv()

connection = pymysql.connect(
    host= os.environ['MYSQL_HOST'],
    user= os.environ['MYSQL_USER'],
    password= os.environ['MYSQL_PASSWORD'],
    database= os.environ['MYSQL_DATABASE'],
    cursorclass= pymysql.cursors.DictCursor,
)

#ABRINDO A CONEXÃO COM A BASE DE DADOS
with connection: 
    #CRIANDO UM CURSOR(PONTEIRO) PARA EXECUTAR AS AÇÕES
    with connection.cursor() as cursor: 
        #SQL

        #Criando uma tabela, porém não é convencional criar uma tabela dessa forma 
        cursor.execute(
        f'CREATE TABLE IF NOT EXISTS {TABLE_NAME} (' #Criando a tabela 'customers' caso ela não exista
        'id INT NOT NULL AUTO_INCREMENT, ' #Criando a coluna id com os requisitos: inteiros, não vazio e autoincrementável
        'nome VARCHAR(50) NOT NULL, ' #Criando a coluna nome com os requisitos: tipo caracteres com limite 50, e não vazio
        'idade INT NOT NULL, ' #Criando a coluna idade com os requisitos: inteiros e não vazio
        'PRIMARY KEY (id) ' #Decretando o id como chave primária
        ') ' 
        )
        #CUIDADO: ISSO LIMPA A TABELA 
        cursor.execute(f'TRUNCATE TABLE {TABLE_NAME} ')

    connection.commit()

    #Início da inserção e manipulação de dados 
    #Inserindo poucos dados
    with connection.cursor() as cursor: 
        sql = (
            f'INSERT INTO {TABLE_NAME} '  #Insere dados na tabela selecionada 
            '(nome, idade) ' #Colunas que eu quero preencher 
            'VALUES ' #Comando para enviar os valores 
            '(%(nome)s, %(idade)s) ' #Placeholders (lugares reservados) para os valores que serão enviados  
        )

        #Dados que preencherão os lugares reservados no comado insert/inserir, pode utilizar qualquer iterável
        data = { 
            "nome": "Benício",
            "idade": 24,
        }
        cursor.execute(sql, data)

    connection.commit()

    #Inserindo diversos dados de uma só vez
    with connection.cursor() as cursor: 
        sql = (
            f'INSERT INTO {TABLE_NAME} '  #Insere dados na tabela selecionada 
            '(nome, idade) ' #Colunas que eu quero preencher 
            'VALUES ' #Comando para enviar os valores 
            '(%(nome)s, %(idade)s) ' #Placeholders (lugares reservados) para os valores que serão enviados  
        )

        #Dados que preencherão os lugares reservados no comado insert/inserir
        data2 = (
            {"nome": "Christian","idade": 50, },
            {"nome": "Keila","idade": 44, },
            {"nome": "Mariana","idade": 17, },
            {"nome": "Mendonça","idade": 62, },
            {"nome": "Vânia","idade": 65, },
        )

        cursor.executemany(sql, data2) #Comando utilizado para inserir vários valores em uma única execução
    
    connection.commit()

    #Lendo os valores com SELECT
    with connection.cursor() as cursor: 
        # id_recebido = int(input('Digite um id: ')) solicita um id para o usuário
        sql = (
            f'SELECT * FROM {TABLE_NAME} '  #Busca os dados selecionados na base de dados
            # 'WHERE id = 5 ' O comando where cria um filtro para a passagem exclusiva do dado solicitado
            # 'WHERE id = %s ' Comando where com placeholders para substituir o id solicitado
            )
            
        cursor.execute(sql) # , id_recebido
        exibicao = cursor.fetchall()

        for row in exibicao:
            print(row)

    print() # apenas para separar a exibição 
    
    # Deletando valores na tabela com DELETE
    with connection.cursor() as cursor: 
        id_recebido_delete = int(input('Digite um id para deletar: ')) #solicita um id para o usuário
        sql = (
            f'DELETE FROM {TABLE_NAME} '  #Busca os dados selecionados na base de dados 
            'WHERE id = %s' #Seleciona o id a ser deletado
        )
            
        cursor.execute(sql, id_recebido_delete) 
        connection.commit()

        cursor.execute(f'SELECT * FROM {TABLE_NAME} ') 
        for row in cursor.fetchall():
            print(row)


    print() # apenas para separar a exibição 

    # Modificando valores na tabela com UPDATE
    with connection.cursor() as cursor: 
        id_recebido_modificar = int(input('Digite um id para modificar: ')) #solicita um id para o usuário
        nome_modificado = str(input('Digite o nome que você deseja: ')) #solicita um nome para o usuário
        idade_modificada = int(input('Digite uma idade: ')) #solicita uma idade para o usuário

        #Organizando os dados em um dicionário
        dados = {
            "nome": nome_modificado,
            "idade": idade_modificada,
            "id": id_recebido_modificar
        }

        sql = (
            f'UPDATE {TABLE_NAME} '  #Busca os dados selecionados na base de dados 
            'SET nome = %(nome)s, idade = %(idade)s ' #Modificando os valores de nome e idade
            'WHERE id = %(id)s ' #Seleciona o id a ser deletado
        )
            
        cursor.execute(sql, dados) 
        connection.commit()

        cursor.execute(f'SELECT * FROM {TABLE_NAME} ') 
        for row in cursor.fetchall():
            print(row)
