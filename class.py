# Parent class
class Smartphone:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.__price = price  # private attribute to demonstrate encapsulation

    def make_call(self, number):
        print(f"{self.brand} {self.model} is calling {number}...")

    def send_message(self, number, message):
        print(f"Sending message to {number}: {message}")

    def get_price(self):
        return self.__price  # access private attribute safely

    def set_price(self, new_price):
        if new_price > 0:
            self.__price = new_price
        else:
            print("Price must be positive!")

# Child class demonstrating inheritance and polymorphism
class SmartphoneWithCamera(Smartphone):
    def __init__(self, brand, model, price, camera_megapixels):
        super().__init__(brand, model, price)  # initialize parent attributes
        self.camera_megapixels = camera_megapixels

    # Polymorphism: overriding method
    def take_photo(self):
        print(f"Taking a photo with {self.camera_megapixels}MP camera!")

# Creating objects
phone1 = Smartphone("Samsung", "Galaxy S21", 999)
phone2 = SmartphoneWithCamera("Apple", "iPhone 14", 1200, 12)

# Using methods
phone1.make_call("123-456-7890")
phone2.make_call("987-654-3210")
phone2.take_photo()

# Encapsulation in action
print(f"Original price: ${phone2.get_price()}")
phone2.set_price(1100)
print(f"Updated price: ${phone2.get_price()}")
