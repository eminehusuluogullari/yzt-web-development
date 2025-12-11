from pydantic import BaseModel
# yukardakılerı ınheıtance alınca  classlarımzıda verı tıplerını belırtebılıyoruz

class ProdyctPydantic(BaseModel):
    name:str
    price:float
    in_stock:bool

if __name__ == '__main__':
    external_data={ # burda sozluk gıbı kullanılmıs
        "name":"laptop",
        "price":"999.99",
        "in_stock":"True"
    }

    product= ProdyctPydantic(
        name=external_data.get("name"),
        price=external_data.get("price"),
        in_stock=external_data.get("in_stock")
    )

    print(type(product.name))
    print(type(product.price))
    print(type(product.in_stock))








