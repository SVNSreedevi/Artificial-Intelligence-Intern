from scraper import fetch_product_details

if __name__ == "__main__":
    product = input("Enter product name to search on Flipkart: ")
    data = fetch_product_details(product)
    if data:
        print("\n--- Product Info ---")
        print(f"Name: {data['name']}")
        print(f"Price: {data['price']}")
        print(f"Image: {data['image']}")
        print(f"Link: {data['link']}")
    else:
        print("❌ Product not found.")
