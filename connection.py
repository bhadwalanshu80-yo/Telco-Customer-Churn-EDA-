import pymysql
conn=pymysql.connect(
    host="localhost",
    user="root",
    password="7876637705",
    database="schooldb"
)
csr=conn.cursor()