import sys
import os

# Ensure src module can be imported if running from root
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.market_orders import place_market_order
from src.limit_orders import place_limit_order
from src.advanced.stop_limit import place_stop_limit_order
from src.advanced.oco import place_oco_order
from src.advanced.twap import twap_order
from src.advanced.grid import grid_trading

def print_menu():
    print("\n=== Binance Futures Trading Bot ===")
    print("1. Place Market Order")
    print("2. Place Limit Order")
    print("3. Place Stop-Limit Order")
    print("4. Place OCO Order")
    print("5. Place TWAP Order")
    print("6. Place Grid Order")
    print("7. Exit")
    print("===================================")

def get_input(prompt):
    return input(prompt).strip()

def main():
    while True:
        print_menu()
        choice = get_input("Enter your choice (1-7): ")

        if choice == '1':
            print("\n--- Place Market Order ---")
            symbol = get_input("Enter Symbol (e.g., BTC/USDT): ")
            side = get_input("Enter Side (buy/sell): ")
            quantity = get_input("Enter Quantity: ")
            
            try:
                place_market_order(symbol, side, quantity)
            except Exception as e:
                print(f"Error: {e}")

        elif choice == '2':
            print("\n--- Place Limit Order ---")
            symbol = get_input("Enter Symbol (e.g., BTC/USDT): ")
            side = get_input("Enter Side (buy/sell): ")
            quantity = get_input("Enter Quantity: ")
            price = get_input("Enter Price: ")
            
            try:
                place_limit_order(symbol, side, quantity, price)
            except Exception as e:
                print(f"Error: {e}")

        elif choice == '3':
            print("\n--- Place Stop-Limit Order ---")
            symbol = get_input("Enter Symbol (e.g., BTC/USDT): ")
            side = get_input("Enter Side (buy/sell): ")
            quantity = get_input("Enter Quantity: ")
            price = get_input("Enter Price: ")
            stop_price = get_input("Enter Stop Price: ")
            
            try:
                place_stop_limit_order(symbol, side, quantity, price, stop_price)
            except Exception as e:
                print(f"Error: {e}")

        elif choice == '4':
            print("\n--- Place OCO Order ---")
            symbol = get_input("Enter Symbol (e.g., BTC/USDT): ")
            side = get_input("Enter Side (buy/sell): ")
            quantity = get_input("Enter Quantity: ")
            price = get_input("Enter Take Profit Price: ")
            stop_price = get_input("Enter Stop Loss Price: ")
            
            try:
                place_oco_order(symbol, side, quantity, price, stop_price)
            except Exception as e:
                print(f"Error: {e}")

        elif choice == '5':
            print("\n--- Place TWAP Order ---")
            symbol = get_input("Enter Symbol (e.g., BTC/USDT): ")
            side = get_input("Enter Side (buy/sell): ")
            total_qty = get_input("Enter Total Quantity: ")
            duration = get_input("Enter Duration (minutes): ")
            chunks = get_input("Enter Number of Chunks: ")
            
            try:
                twap_order(symbol, side, total_qty, duration, chunks)
            except Exception as e:
                print(f"Error: {e}")

        elif choice == '6':
            print("\n--- Place Grid Order ---")
            symbol = get_input("Enter Symbol (e.g., BTC/USDT): ")
            qty_per_grid = get_input("Enter Quantity Per Grid: ")
            lower_price = get_input("Enter Lower Price: ")
            upper_price = get_input("Enter Upper Price: ")
            levels = get_input("Enter Number of Levels (>=2): ")
            
            try:
                grid_trading(symbol, qty_per_grid, lower_price, upper_price, levels)
            except Exception as e:
                print(f"Error: {e}")

        elif choice == '7':
            print("Exiting...")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
