import os

from dotenv import load_dotenv

# ensure .env in the project root is read and overrides
load_dotenv(dotenv_path=".env", override=True)


def main():
    print("Hello from langchain course!")
    print("cwd:", os.getcwd())
    print(".env exists:", os.path.exists(".env"))
    print(os.environ.get("OPENAI_API_KEY"))


if __name__ == "__main__":
    main()
