import sys
from stats import get_book_text, get_book_word_count, get_character_counts

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    print('============ BOOKBOT ============')
    print('Analyzing book found at books/frankenstein.txt...')
    book_content : str = get_book_text(sys.argv[1])
    print('----------- Word Count ----------')
    word_count : int = get_book_word_count(book_content)
    print(f'Found {word_count} total words')
    print('-------- Character Count -------')
    character_counts : list[dict] = get_character_counts(book_content)
    for count in character_counts:
        print(f"{count["char"]}: {count["count"]}")
    print("============= END ===============")
    
if __name__ == "__main__":
    main()