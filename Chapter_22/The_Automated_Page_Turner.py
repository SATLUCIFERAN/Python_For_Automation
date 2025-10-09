
import requests
from bs4 import BeautifulSoup
import time 

base_url = "http://quotes.toscrape.com"
url = base_url
print("Starting to scrape quotes across multiple pages...\n")

# Use a while loop to continue as long as a "Next" page exists.
while url:
    # 1. Fetch the page content.
    try:
        response = requests.get(url)
        response.raise_for_status() # This will raise an exception for HTTP errors
    except requests.exceptions.RequestException as e:
        print(f"Error fetching {url}: {e}")
        break

    # 2. Parse the HTML.
    soup = BeautifulSoup(response.text, 'html.parser')

    # 3. Find and print all the quotes on the current page.    
    quote_elements = soup.find_all('div', class_='quote')
    for quote_element in quote_elements:
        quote_text = quote_element.find('span', class_='text').get_text()
        author_name = quote_element.find('small', class_='author').get_text()
        print(f"Quote: {quote_text}\nAuthor: {author_name}\n---")

    # 4. Find the "Next" button's link.
    # The 'li' tag with the class 'next' contains the link.
    next_li = soup.find('li', class_='next')

    # 5. Check if the next page exists.
    if next_li:
        next_page_link = next_li.find('a')['href']
        url = base_url + next_page_link # Build the full URL for the next page
        print(f"\nFound next page: {url}\n")
        time.sleep(2) # Be polite! Wait a couple of seconds before the next request.
    else:
        url = None # Set URL to None to stop the while loop.

print("\nFinished scraping all pages!")