import sys

from stats import get_num_words
from stats import count_words
from stats import sort



def get_book_text(path):
    with open(path) as f:
        return f.read()



if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    

    path = sys.argv[1]

    print(f"Found {get_num_words(get_book_text(path))} total words")
    count_words = count_words(get_book_text(path))
    dict = sort(count_words)
    for key, value in dict.items():
        if key.isalpha():
            print(f"{key}: {value}")

