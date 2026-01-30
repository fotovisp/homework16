import psycopg

host = 'localhost'
port = 5432
user = 'postgres'
#password = 'postgres'
password = 'postgre'

try:
    with psycopg.connect(host=host, port=port, user=user, password=password, dbname='postgres') as conn:
        conn.autocommit = True
        cursor = conn.execute("CREATE DATABASE cinema_online WITH ENCODING 'utf-8';")
        cursor.close()
except Exception as e:
    print("Database already exists")

try:
    with psycopg.connect(host=host, port=port, user=user, password=password, dbname='cinema_online') as conn:
        conn.autocommit = True
        cursor = conn.execute("""CREATE TABLE films(
        id         SERIAL PRIMARY KEY,
        name       VARCHAR(50) NOT NULL,
        price      MONEY NOT NULL,
        release_date DATE NOT NULL);""")
        cursor.close()
except Exception as e:
    print("Table already exists")



# try:
#     with psycopg.connect(host=host, port=port, user=user, password=password, dbname='cinema_online') as conn:
#         conn.autocommit = True
#         cursor = conn.execute("""
#     INSERT INTO films VALUES
#     (1, 'film_1', '$123.45', '2017-03-23'),
#     (2, 'film_2', '$234.56', '2020-07-16')
#     ;""")
# except psycopg.OperationalError as e:
#     print("error", e)

#додавання в таблицю без айді
try:
    with psycopg.connect(host=host, port=port, user=user, password=password, dbname='cinema_online') as conn:
        conn.autocommit = True
        cursor = conn.execute("""
    INSERT INTO films (name, price, release_date)VALUES
    ('film_1', '$123.45', '2017-03-23'),
    ('film_2', '$234.56', '2020-07-16')
    ;""")
except Exception as e:
    print("error", e)