import re

discount_stage = {
    "stage": 0
}

def generate_response(user_input, product):
    user_input = user_input.lower()

    # Greeting
    if any(word in user_input for word in ["hi", "hello", "hey", "namaste"]):
        return "Hello! 😊 Nenu meeku e-commerce product details, price, discounts and suggestions ivvagalanu."

    # Discount logic
    if "discount" in user_input or "thakkuva cheyyandi" in user_input:
        if discount_stage["stage"] == 0:
            discount_stage["stage"] = 1
            return "Okay! 🤑 Mee kosam 15% discount istanu."
        elif discount_stage["stage"] == 1:
            discount_stage["stage"] = 2
            return "Hmm.. okay, 10% istanu inka final. 😅"
        else:
            return "Sorry 😓 inka discount cheyyalem, idi final price."

    # If product found from scraper
    if product and product['title']:
        msg = f"""<b>{product['title']}</b><br>
        💰 Price: {product['price']}<br>
        🖼️ <img src="{product['image']}" width="200"><br>
        🔗 <a href="{product['link']}" target="_blank">Click to Buy</a><br><br>
        📋 Features: {product['features']}
        """
        return msg

    # If no product matched
    return "Sorry 😔 aa product ki sammandhinchi em levu. Product peru clear ga cheppandi (Ex: iPhone 14, Realme C55, etc)."
