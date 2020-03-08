import sqlite3

conn = sqlite3.connect('test.db')

print('opened database successfully')

sql = """
        CREATE TABLE webs
    (
        id INTEGER PRIMARY KEY NOT NULL,
        name VARCHAR(50)    NOT NULL ,
        base_url VARCHAR(100)   NOT NULL,
        create_time INT NOT NULL
    )
"""
c = conn.cursor()
c.execute('DROP TABLE IF EXISTS webs')
c.execute(sql)
print('TABLE CREATED SUCCESSFULLY')
