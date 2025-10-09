

#### Create: ####
book_details = {
    "title": "Python for Automation",
    "pages": 250,
    "published": False,
    "authors": ["Alex", "Ben"] # Values can be other collections!
}
print(f"Book details: {book_details}")
# Output: Book details: {'title': 'Python for Automation', 'pages': 250, 'published': False, 'authors': ['Alex', 'Ben']}


#### Access: ####
print(f"Book title: {book_details['title']}")
print(f"First author: {book_details['authors'][0]}") # Accessing an item within a list value
# Output: First author: Alex



#### Change: ####
book_details["pages"] = 260 # Let's add a few more pages!
print(f"Updated pages: {book_details['pages']}")
# Output: Updated pages: 260



#### Add: ####

book_details["word_count"] = 55000
print(f"Details with word count: {book_details}")
# Output: Details with word count: {'title': 'Python for Automation', 'pages': 260, 'published': False, 'authors': ['Alex', 'Ben'], 'word_count': 55000}




#### Slicing (Indirectly): ####
all_keys = list(book_details.keys())
print(f"all_keys:{all_keys}")

# Get the last two keys using a negative slice
last_two_keys = all_keys[-2:]
print(f"last_two_keys:{last_two_keys}")
# Output: ['published', 'authors']

# Now, let's get a subset of our data
# Create a new dictionary from a subset of items
subset_info = {k: book_details[k] for k in all_keys[:2]}
print(f"subset_info:{subset_info}")
# Output: {'title': 'Python for Automation', 'pages': 250}
