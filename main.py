import sys
from stats import get_num_words, character_dict_to_sorted_list, get_character_dict

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    path_of_book = sys.argv[1]
    content = get_book_content(path_of_book)
    num_words = get_num_words(content)
    character_dict = get_character_dict(content)
    character_sorted_list = character_dict_to_sorted_list(character_dict)
    print_report(path_of_book, num_words, character_sorted_list)

def get_book_content(path):
    with open(path) as f:
        return f.read()

def print_report(path_of_book, num_words, character_sorted_list):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {path_of_book}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for item in character_sorted_list:
        if not item["char"].isalpha():
            continue
        print(f"{item['char']}: {item['num']}")
    print("============= END ===============")

main()
