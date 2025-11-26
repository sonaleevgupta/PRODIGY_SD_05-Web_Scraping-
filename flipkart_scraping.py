import requests
from bs4 import BeautifulSoup
import csv
import time
import matplotlib.pyplot as plt

def plot_price_vs_rating(data):
    prices = [int(d['Price'].replace('₹', '').replace(',', '')) for d in data if d['Rating'] != "No rating"]
    ratings = [float(d['Rating']) for d in data if d['Rating'] != "No rating"]

    plt.scatter(ratings, prices, color='teal')
    plt.xlabel("Rating")
    plt.ylabel("Price (₹)")
    plt.title("Flipkart Products: Price vs Rating")
    plt.grid(True)
    plt.show()
def get_flipkart_data(query, pages=3):
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
    }
    base_url = "https://www.flipkart.com/search?q={}&page={}"
    results = []

    for page in range(1, pages + 1):
        url = base_url.format(query.replace(" ", "+"), page)
        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.text, "html.parser")

        products = soup.find_all("div", class_="_1AtVbE")

        for item in products:
            title = item.find("div", class_="_4rR01T")
            price = item.find("div", class_="_30jeq3")
            rating = item.find("div", class_="_3LWZlK")

            if title and price:
                results.append({
                    "Title": title.text.strip(),
                    "Price": price.text.strip(),
                    "Rating": rating.text.strip() if rating else "No rating"
                })

        time.sleep(1)  # Be polite to Flipkart's servers

    return results

def save_to_csv(data, filename="flipkart_products.csv"):
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["Title", "Price", "Rating"])
        writer.writeheader()
        writer.writerows(data)

if __name__ == "__main__":
    search_term = input("Enter product to search on Flipkart: ")
    print("🔍 Scraping Flipkart...")
    data = get_flipkart_data(search_term, pages=3)
    save_to_csv(data)
    print(f"✅ Scraped {len(data)} products and saved to flipkart_products.csv")

    plot_price_vs_rating(data)
    