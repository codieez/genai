!pip install wikipedia wikipedia-api requests beautifulsoup4
import wikipediaapi
import wikipedia
import requests
from bs4 import BeautifulSoup
import re

def fetch_info(name):
    try:
        p = wikipedia.page(name, auto_suggest=True)
        s = wikipedia.summary(name, sentences=2, auto_suggest=True)

        soup = BeautifulSoup(requests.get(p.url).text, "html.parser")
        rows = soup.select(".infobox tr")

    except wikipedia.exceptions.DisambiguationError as e:
        return f"Disambiguation Error: {e.options}"

    except wikipedia.exceptions.PageError:
        return f"No page found for {name}"

    except Exception as e:
        return f"Wikipedia fetch error: {e}"

    founded = "Not Found"
    headquarters = "Not Found"

    for r in rows:
        header = r.find("th")
        data = r.find("td")

        if header and data:
            key = header.get_text(" ", strip=True).lower()
            value = data.get_text(" ", strip=True)

            if any(x in key for x in ["founded", "established", "formation"]):
                founded = value

            if any(x in key for x in ["headquarters", "location", "campus"]):
                headquarters = value

    if founded == "Not Found":
        match = re.search(r"(established|founded).*?(\d{4})", p.content.lower())
        if match:
            founded = match.group(2)

    if headquarters == "Not Found":
        summary_lower = s.lower()

        match = re.search(r"headquartered in ([a-z,\s]+)", summary_lower)
        if match:
            headquarters = match.group(1).title()
        else:
            match = re.search(r"located in ([a-z,\s]+)", summary_lower)
            if match:
                headquarters = match.group(1).title()

    branches = [
        c for c in ["New York", "London", "Tokyo", "Bangalore", "Davanagere"]
        if c.lower() in p.content.lower()
    ]

    branch_text = ", ".join(branches) if branches else "Not Found"

    return (
        f"Name: {name}\n"
        f"Founded: {founded}\n"
        f"Headquarters: {headquarters}\n"
        f"Branches: {branch_text}\n"
        f"Summary: {s}"
    )

print(fetch_info(input("Enter institution name: ")))