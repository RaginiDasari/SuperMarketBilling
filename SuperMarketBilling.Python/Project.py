import datetime
import random
import os

class SuperMarketBilling:
    def __init__(self):
        self.products = {
            101: ["Rice", 60],
            102: ["Sugar", 45],
            103: ["Milk", 30],
            104: ["Bread", 25],
            105: ["Eggs", 6],
            106: ["Oil", 150],
            107: ["Tea", 120],
            108: ["Coffee", 140],
            109: ["Salt", 20],
            110: ["Butter", 55]
        }

        self.cart = {}
        self.GST = 0.05   # 5% GST
        self.discount = 0

    def show_products(self):
        print("\n========== AVAILABLE PRODUCTS ==========")
        print("Code\tName\t\tPrice(₹)")
        print("----------------------------------------")
        for code, data in self.products.items():
            print(f"{code}\t{data[0]:15} ₹{data[1]}")
        print("----------------------------------------")

    def add_to_cart(self):
        self.show_products()
        
        try:
            code = int(input("Enter product code: "))
            if code not in self.products:
                print("❌ Invalid product code!")
                return

            qty = int(input("Enter quantity: "))
            if qty <= 0:
                print("❌ Quantity must be positive!")
                return

            if code in self.cart:
                self.cart[code] += qty
            else:
                self.cart[code] = qty

            print(f"✔ Added {qty} x {self.products[code][0]}")
        
        except ValueError:
            print("❌ Enter valid numbers!")

    def remove_from_cart(self):
        if not self.cart:
            print("Cart is empty!")
            return

        print("\nItems in Cart:")
        for code, qty in self.cart.items():
            print(f"{code} - {self.products[code][0]} (Qty: {qty})")

        try:
            code = int(input("Enter product code to remove: "))
            if code in self.cart:
                del self.cart[code]
                print("✔ Item removed!")
            else:
                print("❌ Item not found in cart!")
        except:
            print("❌ Enter a valid code!")

    def apply_discount(self):
        try:
            amount = float(input("Enter discount percentage: "))
            if amount < 0 or amount > 100:
                print("❌ Invalid discount!")
                return
            self.discount = amount / 100
            print(f"✔ Discount of {amount}% applied!")
        except:
            print("❌ Enter a valid number!")

    def generate_bill(self):
        if not self.cart:
            print("Cart is empty!")
            return

        bill_no = random.randint(10000, 99999)
        date_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        total = 0

        print("\n=============== SUPERMARKET BILL ===============")
        print(f"Bill No: {bill_no}")
        print(f"Date: {date_time}")
        print("------------------------------------------------")
        print("Item\t\tQty\tPrice\tTotal")
        print("------------------------------------------------")

        for code, qty in self.cart.items():
            name, price = self.products[code]
            line_total = qty * price
            total += line_total
            print(f"{name:15} {qty}\t₹{price}\t₹{line_total}")

        gst_amount = total * self.GST
        discount_amount = total * self.discount
        grand_total = total + gst_amount - discount_amount

        print("------------------------------------------------")
        print(f"Subtotal:\t\t\t₹{total}")
        print(f"GST (5%):\t\t\t₹{gst_amount:.2f}")
        print(f"Discount:\t\t\t₹{discount_amount:.2f}")
        print("------------------------------------------------")
        print(f"Grand Total:\t\t\t₹{grand_total:.2f}")
        print("=================================================")

        # Save Bill to File
        filename = f"Bill_{bill_no}.txt"
        with open(filename, "w") as file:
            file.write("=============== SUPERMARKET BILL ===============\n")
            file.write(f"Bill No: {bill_no}\n")
            file.write(f"Date: {date_time}\n")
            file.write("------------------------------------------------\n")
            file.write("Item\tQty\tPrice\tTotal\n")
            file.write("------------------------------------------------\n")

            for code, qty in self.cart.items():
                name, price = self.products[code]
                line_total = qty * price
                file.write(f"{name}\t{qty}\t₹{price}\t₹{line_total}\n")

            file.write("------------------------------------------------\n")
            file.write(f"Subtotal:\t₹{total}\n")
            file.write(f"GST:\t₹{gst_amount:.2f}\n")
            file.write(f"Discount:\t₹{discount_amount:.2f}\n")
            file.write(f"Grand Total:\t₹{grand_total:.2f}\n")
            file.write("=================================================\n")

        print(f"💾 Bill saved as {filename}")

    def menu(self):
        while True:
            print("\n=========== SUPERMARKET MENU ===========")
            print("1. Show Products")
            print("2. Add Item to Cart")
            print("3. Remove Item from Cart")
            print("4. Apply Discount")
            print("5. Generate Bill")
            print("6. Exit")
            print("=========================================")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.show_products()
            elif choice == "2":
                self.add_to_cart()
            elif choice == "3":
                self.remove_from_cart()
            elif choice == "4":
                self.apply_discount()
            elif choice == "5":
                self.generate_bill()
            elif choice == "6":
                print("Thank you for shopping with us! 🛒")
                break
            else:
                print("❌ Invalid choice! Try again.")


if __name__ == "__main__":
    system = SuperMarketBilling()
    system.menu()
