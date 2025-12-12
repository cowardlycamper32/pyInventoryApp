import openfoodfacts as off
URL = "https://world.openfoodfacts.net"

obj = off.API(user_agent="TestInventoryApp/1.0 g.hickman2022@gmail.com")

def getName(code):
    product = obj.product.get(code, fields=["code", "product_name"])
    return product