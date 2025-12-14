import sys

from stats import count_words, count_chars

from report import make_header, make_word_count, make_char_count


def get_book_text(filepath: str):
    text = ""
    with open(filepath) as f:
        text = f.read()
    return text


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    path = sys.argv[1]
    txt = get_book_text(path)
    count = count_words(txt)
    char_count = count_chars(txt)

    make_header(path)
    make_word_count(count)
    make_char_count(char_count)


if __name__ == "__main__":
    main()
