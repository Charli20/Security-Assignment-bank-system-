import os
import subprocess
from datetime import datetime
from dotenv import load_dotenv


load_dotenv()


DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")


BACKUP_FOLDER = "backups"


PG_DUMP_PATH = r"C:\Program Files\PostgreSQL\18\bin\pg_dump.exe"



def create_backup():

    if not os.path.exists(BACKUP_FOLDER):

        os.makedirs(BACKUP_FOLDER)


    timestamp = datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )


    backup_file = os.path.join(
        BACKUP_FOLDER,
        f"bank_backup_{timestamp}.sql"
    )


    env = os.environ.copy()

    env["PGPASSWORD"] = DB_PASSWORD


    command = [

        PG_DUMP_PATH,

        "-U",
        DB_USER,

        "-h",
        DB_HOST,

        "-p",
        DB_PORT,

        "-d",
        DB_NAME,

        "-f",
        backup_file

    ]


    subprocess.run(
        command,
        env=env,
        check=True
    )


    return backup_file