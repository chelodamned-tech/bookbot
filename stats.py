import sys
print('============ BOOKBOT ===========')
print(f'Analyzing book found at {sys.argv[1]}')
# Reads the content of a file
filpath = sys.argv[1]
def get_book_text(filepath):
    with open(filepath) as f:
        return f.read()
#takes the content of a file to print it in the console
def book():
    filepath = sys.argv[1]
    book_text = get_book_text(filepath)
    return(book_text)

book_text = book()
#Count the amount of words in book variable

def word_count():
    num_words = len(book_text.split())
    return(f'Found {num_words} total words')

print('---------- Word Count -----------')
print(word_count())

def character_count():
    lower_books = book_text.lower()
    char_count = {}
    for char in lower_books:
        if char in char_count:
            char_count[char]+=1
        else:   
            char_count[char]=1
    return char_count

counts = character_count()


def sort_characters(counts):
    def sort_key(item):
        return item["num"]
    sorted_list = []
    for char, count in counts.items():
        if char.isalpha():
            sorted_list.append({"char": char, "num": count})
    sorted_list.sort(key=sort_key, reverse=True)
    return sorted_list

print('--------- Character Count ---------')

sorted_chars = sort_characters(counts)

for item in sorted_chars:
    print(f"{item['char']}: {item['num']}")    
print('============ END ===========')





