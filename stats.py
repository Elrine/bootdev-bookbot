def get_book_text(filepath: str) -> str:
    """Get the content of a book file

    Args:
        filepath (str): file path of the book

    Returns:
        str: content of the book
    """
    with open(filepath, "r") as file:
        return file.read()

def get_book_word_count(text: str) -> int:
    """Count the word of a text

    Args:
        text (str): text to count

    Returns:
        int: count of word
    """
    return len(text.split())

def get_character_counts(text: str) -> list[dict]:
    """Count the characters of a text

    Args:
        text (str): text to count

    Returns:
        int: count of characters
    """
    counts : list[dict] = []
    for char in text.lower():
        if char.isalpha():
            found = False
            for entry in counts:
                if entry['char'] == char:
                    entry['count'] += 1
                    found = True
                    break
            if not found:
                counts.append({'char': char, 'count': 1})
    counts.sort(key=lambda x: x['count'], reverse=True)
    return counts