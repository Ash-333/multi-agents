from langchain.tools import tool
import requests
from bs4 import BeautifulSoup
from tavily import TavilyClient
import os
from dotenv import load_dotenv
from rich import print

load_dotenv()

tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

@tool
def web_search(query:str)->str:
    """Search the web for recent and reliable information on a topic. Return titles, urls and snippets"""
    results =tavily.search(query, num_results=5)
    out=[]
    
    for r in results['results']:
        out.append(
            f"Title:{r['title']}\n URL:{r['url']}\n Snippet:{r['content'][:300]}\n"
        )
    return "\n----\n".join(out)

@tool
def web_scrape(url:str)->str:
    """Scrape the content of a webpage and return the text content"""
    try:
        response = requests.get(url, timeout=8, headers={'User-Agent': 'Mozilla/5.0'})
        soup = BeautifulSoup(response.text, 'html.parser')
        for tag in soup(['script', 'style', 'header', 'footer', 'nav', 'aside']):
            tag.decompose()
        return soup.get_text()[:3000]  # Return first 3000 characters
    except Exception as e:
        return f"Could not scrape the webpage: {str(e)}"
    
#print(web_scrape.invoke("https://kathmandupost.com/national/2026/06/22/more-than-2-000-indian-vehicles-enter-nepal-daily-through-six-border-points"))
