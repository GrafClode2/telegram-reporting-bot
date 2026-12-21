from Config import SERVER,DATABASE,Pass,Login,driver
import pyodbc


def get_connection():
    connection_string = (
        f'DRIVER={{{driver}}};'
        f'SERVER={SERVER};'
        f'DATABASE={DATABASE};'
        f'UID={Login};'
        f'PWD={Pass};'
    )
    return pyodbc.connect(connection_string)
def get_data(name):

    conn=get_connection()
    cursor=conn.cursor()
    query="SELECT Name as Объект, Case When Value = 0 THEN 'Выкл' when Value = 1 THEN 'Вкл' ELSE CAST(round(Value,2) AS VARCHAR(20)) END AS Значение, CONVERT(VARCHAR(16), LastValueTime, 120) as 'Дата\Время'  FROM Table1 WHERE [Name] like ?"
    cursor.execute(query,('%' + name + '%'))
    columns = [column[0] for column in cursor.description]
    rows=cursor.fetchall()
    output = f"{' | '.join(columns)}\n"
    output += "-" * 40 + "\n"
    for row in rows:
        row_str = ' | '.join(str(value) for value in row)
        output += row_str + "\n"
    cursor.close()
    conn.close()
    return output