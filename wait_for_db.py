import time
import psycopg2
from psycopg2 import OperationalError
import os

def wait_for_db():
    """Wait for database to be available"""
    db_url = os.environ.get('DATABASE_URL')
    if not db_url:
        print("DATABASE_URL not found")
        return
    
    # Parse DATABASE_URL
    # postgresql://todouser:todopass@db:5432/todoapp
    parts = db_url.replace('postgresql://', '').split('@')
    user_pass = parts[0].split(':')
    host_port_db = parts[1].split('/')
    host_port = host_port_db[0].split(':')
    
    user = user_pass[0]
    password = user_pass[1]
    host = host_port[0]
    port = int(host_port[1])
    database = host_port_db[1]
    
    max_retries = 30
    retry_count = 0
    
    while retry_count < max_retries:
        try:
            conn = psycopg2.connect(
                host=host,
                port=port,
                user=user,
                password=password,
                database=database
            )
            conn.close()
            print("Database is ready!")
            return True
        except OperationalError as e:
            retry_count += 1
            print(f"Database not ready, retrying... ({retry_count}/{max_retries})")
            time.sleep(2)
    
    print("Database connection failed after maximum retries")
    return False

if __name__ == "__main__":
    wait_for_db()

