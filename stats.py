from io_handler import get_book_text


class BookStats:
    def __init__(self, file_path: str):
        self.file_path = file_path
        self.content = get_book_text(file_path)

    def word_count(self) -> int:
        words = self.content.split()
        return len(words)

    def character_frequency(self) -> dict:
        frequency = {}
        for char in self.content:
            if char.isalpha():
                char = char.lower()
                frequency[char] = frequency.get(char, 0) + 1
        return frequency

    def book_report(self) -> dict:
        return {
            "word_count": self.word_count(),
            "character_frequency": self.character_frequency(),
        }

    def print_book_report(self):
        report = self.book_report()
        print("============ BOOKBOT ============")
        print(f"Analyzing book found at {self.file_path}...")
        print("----------- Word Count ----------")
        print(f"Found {report['word_count']} total words")
        print("--------- Character Count -------")
        for char, freq in sorted(
            report["character_frequency"].items(),
            reverse=True,
            key=lambda item: item[1],
        ):
            print(f"  {char}: {freq}")
