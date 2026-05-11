import sys
from models import Report
from stats import get_num_words, count_characters, build_report_list


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_path = sys.argv[1]
    book_text = get_book_text(book_path)
    num_words = get_num_words(book_text)
    char_dict = count_characters(book_text)
    sorted_char_dict = build_report_list(char_dict)
    print_report(book_path, num_words, sorted_char_dict)


def get_book_text(file_path: str) -> str:
    with open(file_path) as f:
        return f.read()


def print_report(
    book_path: str, num_words: int, sorted_char_dict: list[Report]
) -> None:
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for item in sorted_char_dict:
        if not item.name.isalpha():
            continue
        print(f"{item.name}: {item.num}")
    print("============= END ===============")


if __name__ == "__main__":
    main()
