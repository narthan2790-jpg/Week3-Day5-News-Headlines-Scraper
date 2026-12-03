
import pandas as pd
import requests
from bs4 import BeautifulSoup

URL = "https://www.bbc.com/news"

headers = {
    "User-Agent": "Mozilla/5.0"
}

try:
    # Fetch the webpage
    page = requests.get(URL, headers=headers, timeout=10)

    # Check HTTP status
    page.raise_for_status()

    # Parse HTML
    soup = BeautifulSoup(page.text, "html.parser")

    # Find headline elements
    items = soup.select("#bbc-main article h2")

    headlines = []
    seen = set()

    for item in items:
        headline = item.get_text(strip=True)

        if headline and headline not in seen:
            headlines.append(headline)
            seen.add(headline)

        if len(headlines) == 5:
            break

    # Print top 5 headlines
    if headlines:
        for i, headline in enumerate(headlines, 1):
            print(f"{i}. {headline}")

        # Export to Excel
        df = pd.DataFrame(headlines, columns=["BBC Headlines"])
        df.to_excel("bbc_headlines.xlsx", index=False)

        print("Headlines saved successfully!")

    else:
        print("No headlines found. Check the HTML selector.")

except requests.RequestException as error:
    print("Website request failed:", error)
