def make_header(book_path: str):
    header = (
        f"============ BOOKBOT ============\nAnalyzing book found at {book_path}..."
    )
    print(header)
    return header


def make_word_count(count: str):
    report_count = f"----------- Word Count ----------\n{count}"
    print(report_count)
    return report_count


def make_char_count(char_dict: dict[str, int]):
    start_fragment = "--------- Character Count -------\n"
    ordered: list[tuple[int, str]] = [  #
        (char_dict[char], char) for char in char_dict.keys()
    ]

    ordered.sort(reverse=True)

    swap = []

    output_list = [  #
        f"{i[1]}: {i[0]}" for i in ordered
    ]
    final = start_fragment + "\n".join(output_list)
    print(final)
    return final
