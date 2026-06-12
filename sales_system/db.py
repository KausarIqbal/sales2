import psycopg2

def get_connection():

    conn = psycopg2.connect(
        host="db.ciiekjcxdrulbwsqzddx.supabase.co",
        database="postgres",
        user="postgres",
        password="_#Harlick_1",
        port="5432"
    )

    return conn