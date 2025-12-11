
class Product:
    def __init__(self, name: str, price: float, in_stock: int): # name:str derssek verı tıpını belırtmıs oluutz ama bu bı ıse yaramıyor
        # asaıda ınt boollean olarak da kullanabılrısın
        self.name = name
        self.price = price
        self.in_stock = in_stock

if __name__ == '__main__':
    ornek_product = Product(name="Ornek", price=100, in_stock=True)
    print(ornek_product.in_stock)  # 20


#########################################
class Product:
    def __init__(self, name: str, price: float, in_stock: int): # name:str derssek verı tıpını belırtmıs oluutz ama bu bı ıse yaramıyor
        # asaıda ınt boollean olarak da kullanabılrısın
        self.name = name
        self.price = price
        self.in_stock = in_stock

if __name__ == '__main__':
    external_data={ # burda sozluk gıbı kullanılmıs
        "name":"laptop",
        "price":"999.99",
        "in_stock":"True"
    }

    product= Product(
        name=external_data.get("name"),
        price=external_data.get("price"),
        in_stock=external_data.get("in_stock")
    )

    print(type(product.name))
    print(type(product.price))
    print(type(product.in_stock)) # hepsı str gelir

