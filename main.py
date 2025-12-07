import sys
from stats import count_words, count_characters, break_dictionary


def display_usage():
    print("Usage: python3 main.py <path_to_book>")


def get_book_text(bookpath):
    with open(bookpath) as f:
        file_contents = f.read()
    return file_contents


def run_report(bookpath):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {bookpath}...")
    booktext = get_book_text(bookpath)
    print("----------- Word Count ----------")
    wordcount = count_words(booktext)
    print(f"Found {wordcount} total words")
    print("--------- Character Count -------")
    character_counts = break_dictionary(count_characters(booktext))
    for result in character_counts:
        if result['char'].isalpha():
            print(f"{result['char']}: {result['num']}")
    print("============= END ===============\n")

def main():
    if len(sys.argv) != 2:
        display_usage()
        sys.exit(1)
    run_report(sys.argv[1])


main()