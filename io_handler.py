def get_book_text(file_path: str) -> str:
    with open(f"{file_path}", "r") as file:
        return file.read()
