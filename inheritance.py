class Product:

    def __init__(self, name, price):
        self.name = name
        self.price = price

    def information(self):
        print(f'Name: {self.name}\nPrice: {self.price}')

class DigitalProduct(Product):

    def __init__(self, name, price, format, dimension):
        super().__init__(name, price)
        self.format = format
        self.dimension = dimension

    def download(self):
        print(f'Downloading the product {self.name} in {self.format} format')

product = Digital_Product('Python Guide', 15, 'PDF', '20 MB')
product.information()
product.download()
print(product.format)
print(product.dimension)
