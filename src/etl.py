import mysql.connector

def extract(conn_params, query):
    conn = mysql.connector.connect(**conn_params)
    cursor = conn.cursor()
    cursor.execute(query)
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows

def load(conn_params, insert_query, data):
    conn = mysql.connector.connect(**conn_params)
    cursor = conn.cursor()
    cursor.executemany(insert_query, data)
    conn.commit()
    cursor.close()
    conn.close()

if __name__ == "__main__":
    source1 = {
        'host': 'localhost',
        'user': 'root',
        'password': 'root',
        'database': 'shop1',
        'port': 3307
    }
    source2 = {
        'host': 'localhost',
        'user': 'root',
        'password': 'root',
        'database': 'shop2',
        'port': 3308
    }
    ods = {
        'host': 'localhost',
        'user': 'root',
        'password': 'root',
        'database': 'ods',
        'port': 3309
    }

    sales1 = extract(source1, "SELECT * FROM sales")
    sales2 = extract(source2, "SELECT * FROM sales")
    all_sales = sales1 + sales2

    load(ods, "INSERT INTO all_sales VALUES (%s, %s, %s)", all_sales)
