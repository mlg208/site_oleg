import psycopg2

conn = psycopg2.connect(
    database="clothes",
    user="postgres",
    password="1234",
    host="localhost",
    port=5432
)

print("сайт робит")