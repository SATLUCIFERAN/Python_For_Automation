
# A snippet of messy, unformatted text
messy_title = "  Chapter 1: The  Lazy Person’s GUIDE to python    "
messy_author = "    sansa stark "
messy_category = "Sci-fi  "


clean_title = messy_title.strip().replace("GUIDE to python", "Guide to Python").lower().capitalize()
clean_author = messy_author.strip().title()
clean_category = messy_category.strip().upper()

# Let's see the before and after
print(f"Original Title: '{messy_title}'")
print(f"Cleaned Title:  '{clean_title}'\n")

print(f"Original Author: '{messy_author}'")
print(f"Cleaned Author:  '{clean_author}'\n")

print(f"Original Category: '{messy_category}'")
print(f"Cleaned Category:  '{clean_category}'")