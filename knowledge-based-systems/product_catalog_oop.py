# Define the base class for all products
class Product:
    def __init__(self, product_id, name, brand, price, stock_quantity):
        self.product_id = product_id
        self.name = name
        self.brand = brand
        self.price = price
        self.stock_quantity = stock_quantity

    def display_info(self):
        return (f"ID: {self.product_id}, Name: {self.name}, Brand: {self.brand}, "
                f"Price: ${self.price}, Stock: {self.stock_quantity}")

# Inherit from Product to create specific product categories

# Smartphones
class Smartphone(Product):
    def __init__(self, product_id, name, brand, price, stock_quantity, os, screen_size, camera_megapixels):
        super().__init__(product_id, name, brand, price, stock_quantity)
        self.os = os
        self.screen_size = screen_size  # in inches
        self.camera_megapixels = camera_megapixels

    def display_info(self):
        base_info = super().display_info()
        return (f"{base_info}, OS: {self.os}, Screen Size: {self.screen_size} inch, "
                f"Camera: {self.camera_megapixels} MP")

# Laptops
class Laptop(Product):
    def __init__(self, product_id, name, brand, price, stock_quantity, processor, ram_gb, storage_gb):
        super().__init__(product_id, name, brand, price, stock_quantity)
        self.processor = processor
        self.ram_gb = ram_gb
        self.storage_gb = storage_gb

    def display_info(self):
        base_info = super().display_info()
        return (f"{base_info}, Processor: {self.processor}, RAM: {self.ram_gb} GB, "
                f"Storage: {self.storage_gb} GB")

# Televisions
class Television(Product):
    def __init__(self, product_id, name, brand, price, stock_quantity, screen_size, resolution):
        super().__init__(product_id, name, brand, price, stock_quantity)
        self.screen_size = screen_size  # in inches
        self.resolution = resolution

    def display_info(self):
        base_info = super().display_info()
        return (f"{base_info}, Screen Size: {self.screen_size} inch, Resolution: {self.resolution}")

# Accessories
class Accessory(Product):
    def __init__(self, product_id, name, brand, price, stock_quantity, accessory_type):
        super().__init__(product_id, name, brand, price, stock_quantity)
        self.accessory_type = accessory_type  # e.g., charger, case, headphones

    def display_info(self):
        base_info = super().display_info()
        return f"{base_info}, Type: {self.accessory_type}"

# Example: Creating a knowledge base as a list to store products
class ECommerceKnowledgeBase:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def display_all_products(self):
        for product in self.products:
            print(product.display_info())

# Instantiate the knowledge base
kb = ECommerceKnowledgeBase()

# Add fake data for various products

# Smartphones
smartphone1 = Smartphone(
    product_id=101,
    name="Galaxy S21",
    brand="Samsung",
    price=799,
    stock_quantity=50,
    os="Android",
    screen_size=6.2,
    camera_megapixels=64
)

smartphone2 = Smartphone(
    product_id=102,
    name="iPhone 13",
    brand="Apple",
    price=999,
    stock_quantity=30,
    os="iOS",
    screen_size=6.1,
    camera_megapixels=12
)

# Laptops
laptop1 = Laptop(
    product_id=201,
    name="MacBook Pro",
    brand="Apple",
    price=1299,
    stock_quantity=20,
    processor="Apple M1",
    ram_gb=16,
    storage_gb=512
)

laptop2 = Laptop(
    product_id=202,
    name="Dell XPS 13",
    brand="Dell",
    price=999,
    stock_quantity=25,
    processor="Intel i7",
    ram_gb=16,
    storage_gb=256
)

# Televisions
tv1 = Television(
    product_id=301,
    name="LG OLED55CXPUA",
    brand="LG",
    price=1499,
    stock_quantity=10,
    screen_size=55,
    resolution="4K UHD"
)

tv2 = Television(
    product_id=302,
    name="Samsung Q80T",
    brand="Samsung",
    price=1199,
    stock_quantity=15,
    screen_size=65,
    resolution="4K UHD"
)

# Accessories
accessory1 = Accessory(
    product_id=401,
    name="Wireless Charger",
    brand="Anker",
    price=29,
    stock_quantity=100,
    accessory_type="Charger"
)

accessory2 = Accessory(
    product_id=402,
    name="Noise Cancelling Headphones",
    brand="Sony",
    price=199,
    stock_quantity=40,
    accessory_type="Headphones"
)

# Add products to the knowledge base
kb.add_product(smartphone1)
kb.add_product(smartphone2)
kb.add_product(laptop1)
kb.add_product(laptop2)
kb.add_product(tv1)
kb.add_product(tv2)
kb.add_product(accessory1)
kb.add_product(accessory2)

# Display all products
kb.display_all_products()