def count_words(booktext):
    return len(booktext.split())


def count_characters(booktext):
    book_characters = {}
    for x in list(booktext):
        if x.lower() in book_characters:
            book_characters[x.lower()] += 1
        else:
            book_characters[x.lower()] = 1
    return book_characters


def sort_on(items):
    return items["num"]


def break_dictionary(input_dict):
    output_list_of_dicts = []
    for k, v in input_dict.items():
        output_list_of_dicts.append({
            "char": k,
            "num": v
        })
    output_list_of_dicts.sort(reverse=True, key=sort_on)
    return output_list_of_dicts