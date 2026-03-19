import requests
from bs4 import BeautifulSoup

def fetch_product_details(product_name):
    try:
        headers = {
            "User-Agent": "Mozilla/5.0"
        }
        query = product_name.replace(" ", "+")
        url = f"https://www.flipkart.com/search?q={query}"
        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.content, "html.parser")

        product = soup.find("a", class_="_1fQZEK") or soup.find("a", class_="IRpwTa")
        if product:
            title = product.find("div", class_="_4rR01T") or product.find("a", class_="IRpwTa")
            price = product.find("div", class_="_30jeq3")
            img = soup.find("img", class_="_396cs4")
            link = "https://www.flipkart.com" + product["href"]
            return {
                "name": title.get_text(strip=True) if title else "No title",
                "price": price.get_text(strip=True) if price else "No price",
                "image": img["src"] if img else "",
                "link": link
            }
        return None
    except Exception as e:
        print("Scraper error:", e)
        return None
