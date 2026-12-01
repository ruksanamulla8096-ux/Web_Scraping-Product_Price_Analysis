import requests
from bs4 import BeautifulSoup
def scrape_product_page(url):
    try:
        headers = {
            "User-Agent": "Mozilla/5.0"
        }
        # Send request to website
        response = requests.get(
            url,
            headers=headers,
            timeout=10
        )
        response.raise_for_status()
        # Read website HTML
        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )
        # Extract product name
        title = soup.find(
            "meta",
            property="og:title"
        )

        if title:
            product_name = title.get("content")
        elif soup.title:
            product_name = soup.title.text.strip()
        else:
            product_name = "Unknown Product"

        # Extract product price
        price = None

        price_tag = soup.find(
            "meta",
            property="product:price:amount"
        )

        if not price_tag:
            price_tag = soup.find(
                "meta",
                itemprop="price"
            )

        if price_tag:
            price = price_tag.get("content")

        # Return collected information
        return {
            "product": product_name,
            "price": float(price) if price else None
        }
    except requests.RequestException as e:
        print("Website request error:", e)
        return None
    except (ValueError, TypeError) as e:
        print("Price conversion error:", e)
        return None
