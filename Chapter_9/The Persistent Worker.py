
# Our target price
target_price = 25.00
current_price = 28.50


while current_price > target_price:
    print(f"Current price is ${current_price}. Still too high. Checking again...")
    
    # Simulate the price changing.
    # In a real bot, we'd replace this with web scraping code.
    current_price -= 0.50

    # This is our guard. If the price reaches the target, we can send a notification.
    if current_price <= target_price:
        print(f"Price has dropped! It's now ${current_price}. Time to buy!")

print("The loop has ended.")