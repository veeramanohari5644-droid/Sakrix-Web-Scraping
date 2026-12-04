
import requests
from bs4 import BeautifulSoup
import pandas as pd

# Website URL
url = "https://books.toscrape.com/"

# Send request to website
response = requests.get(url, timeout=20)
response.encoding = "utf-8"

# Check website response
if response.status_code == 200:
    print("Website connected successfully!")

    # Read website HTML
    soup = BeautifulSoup(response.text, "html.parser")

    # Find all book products
    books = soup.find_all("article", class_="product_pod")

    # Store book information
    book_data = []

    for book in books:
        title = book.h3.a["title"]

        price = book.find(
            "p", class_="price_color"
        ).text.strip()

        availability = book.find(
            "p", class_="instock availability"
        ).text.strip()

        rating = book.find(
            "p", class_="star-rating"
        )["class"][1]

        book_data.append({
            "Book Title": title,
            "Price": price,
            "Availability": availability,
            "Rating": rating
        })

    # Convert data into a DataFrame
    df = pd.DataFrame(book_data)

    # Save data into CSV
    df.to_csv("books_data.csv", index=False, encoding="utf-8-sig")

    print("\nWeb Scraping Completed Successfully!")
    print(df.head())

    print("\nTotal books collected:", len(df))
    print("CSV file saved as books_data.csv")

else:
    print("Website connection failed!")
    print("Status code:", response.status_code)

