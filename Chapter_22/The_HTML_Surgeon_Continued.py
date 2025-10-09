
import requests
from bs4 import BeautifulSoup

# Define the URL.
url = "http://quotes.toscrape.com/"

# Make the GET request.
response = requests.get(url)

# Turn the raw HTML into a beautiful, searchable object.
soup = BeautifulSoup(response.text, 'html.parser')

# Find ALL of the quote elements on the page.
# They are all inside <div> tags with a class of "quote".
quote_elements = soup.find_all('div', class_='quote')

# Now, loop through the list of quotes we found.
for quote_element in quote_elements:
    # Find the quote text within the current quote element.
    quote_text = quote_element.find('span', class_='text').get_text()
    
    # Find the author's name.
    author_name = quote_element.find('small', class_='author').get_text()

    # Print the quote and the author.
    print(f"Quote: {quote_text}")
    print(f"Author: {author_name}")
    print("---")