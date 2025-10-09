
import requests

# Define the URL (the web address) of the page we want to visit.
url = "http://quotes.toscrape.com/"

# Make a GET request to the website.
# This line is where the magic happens! It sends a request and gets a response back.
response = requests.get(url)

# The 'response' object contains all the information from the server.
# The .text attribute holds the raw HTML content of the page as a single string.
html_content = response.text

print("--- The Secret Webpage HTML ---")
print(html_content)