def count_words(s: str):
    num_words = len(s.split())

    msg = f"Found {num_words} total words"
    return msg


def count_chars(s: str):
    value_dict: dict[str, int] = {}
    for char in s:
        if char.lower() not in value_dict:
            value_dict[char.lower()] = 0
        value_dict[char.lower()] += 1
    return value_dict
