
import requests
from bs4 import BeautifulSoup

# Define the URL.
url = "http://quotes.toscrape.com/"

# Make the GET request.
response = requests.get(url)

# Turn the raw HTML into a beautiful, searchable object.
soup = BeautifulSoup(response.text, 'html.parser')

# Find the very first quote on the page.
# We're looking for a specific HTML tag: a <span> with a class of "text".
first_quote_element = soup.find('span', class_='text')

# Grab the text from that element.
first_quote = first_quote_element.get_text()

print("--- The First Quote ---")
print(first_quote)