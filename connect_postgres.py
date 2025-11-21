import os
from dotenv import load_dotenv
import subprocess

load_dotenv()

def connect_to_postgres():
    connection_string = os.getenv("DATABASE_URL")
    try:
        subprocess.run(["psql", connection_string], check=True)
    except subprocess.CalledProcessError as e:
        print("Failed to connect to PostgreSQL:", e)

if __name__ == "__main__":
    connect_to_postgres()