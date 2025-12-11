import openfoodfacts as off
URL = "https://world.openfoodfacts.net"

obj = off.API(user_agent="TestInventoryApp/1.0 g.hickman2022@gmail.com")
prod = obj.product.get("4088600276229", fields=["code", "product_name"])
print(prod)