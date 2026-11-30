
from langchain.tools import tool 

# below These two Python lines import the essential libraries needed for basic web scraping.
import requests #  Loads the requests library, which lets your code send HTTP requests to download a webpage's raw HTML content.
from bs4 import BeautifulSoup # • Imports the BeautifulSoup tool from the bs4 (Beautiful Soup 4) library, which parses that messy HTML so you can easily search and extract specific data like text, links, or tables.

from tavily import TavilyClient # This Python line imports the main tool used to connect your code to Tavily's AI search engine. # web search  
import os # imports Python's built-in os module, which lets your code interact directly with your computer's operating system.
from dotenv import load_dotenv 
from rich import print
load_dotenv()


tavily = TavilyClient(api_key = os.getenv("TAVILY_API_KEY"))

@tool 
def web_search(query:str) -> str:
    """Search the web for 
    recent and reliable information on a given topic. Return Titles, URLs"""

    results = tavily.search(query= query, max_results = 5)

    out = []

    for r in results['results']:
        out.append(
            f"Title : {r['title']}\n URL: {r['url']}\n Snippet: {r['content'][:300]}\n"
        )

    return "\n----\n".join(out)


@tool 
def scrape_url(url: str)-> str: 
    """Scrape and return clean text content from a given URL for 
    deeper reading"""
    try: 
        resp = requests.get(url, timeout = 8, headers = {"User-Agent": "Mozilla/5.0"})
        soup = BeautifulSoup(resp.text , "html.parser")# resp contains raw html data,,,so we need to parse it to extract the text content.BeautifulSoup HTML ko parse karke searchable structure banata hai.

        for tag in soup(["script", "style", 'nav' ,'footer']):
            tag.decompose() # removes unwanted tags from the parsed HTML, so we can focus on the main content of the page.

        return soup.get_text(separator = " ", strip = True)[:3000] # Extract text from the tree, 3000 words only
    except Exception as e:
        return f"Error scraping URL: {str(e)}" # If scraping fails, it returns an error message instead of crashing normally.


