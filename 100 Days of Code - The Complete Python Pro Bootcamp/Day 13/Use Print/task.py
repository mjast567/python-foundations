word_per_page = 0
try:
    pages = int(input("Number of pages: "))
except ValueError:
    print("Please enter an integer")
    pages = int(input("Number of pages: "))
try:
    word_per_page = int(input("Number of words per page: "))
except ValueError:
    print("Please enter an integer")
    word_per_page = int(input("Number of words per page: "))
total_words = pages * word_per_page
print(total_words)
