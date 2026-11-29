import os
from dotenv import load_dotenv

load_dotenv()  # читает файл .env и кладёт переменные в окружение


def print_author():
    author = os.getenv('AUTHOR')  # берём значение переменной AUTHOR
    print(f"Автор проекта: {author}")


print_author()
