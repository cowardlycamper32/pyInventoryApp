import sqlite3

DATABASE_PATH = "inventory.db"

def createDatabase():
    with sqlite3.connect(DATABASE_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute("""CREATE TABLE "inv" (
	                    "Name"	TEXT NOT NULL,
	                    "EAN"	INTEGER NOT NULL UNIQUE,
	                    "Count"	INTEGER NOT NULL,
	                    PRIMARY KEY("EAN")
                        );""")

def insertIntoInv(data):
    with sqlite3.connect(DATABASE_PATH) as conn:
        cursor = conn.cursor()
        # check if EAN already exists in database
        temp = cursor.execute("SELECT Count FROM inv WHERE EAN = ?", (data['code'],)).fetchone()
        if temp is None:
            cursor.execute("INSERT INTO inv VALUES (?,?,?)", (data['product_name'],data['code'],1))
        else:
            cursor.execute("UPDATE inv SET Count = ? WHERE EAN = ?", (temp[0] + 1, data['code']))

def removeFromInv(data):
    with sqlite3.connect(DATABASE_PATH) as conn:
        cursor = conn.cursor()
        # check if EAN exists in database
        record = cursor.execute("SELECT Count FROM inv WHERE EAN = ?", (data['code'],)).fetchone()
        if record is None:
            print("ERROR: Product Wasn't Registered Going In")
        else:
            if record[0] - 1 <= 0:
                cursor.execute("DELETE FROM inv WHERE EAN = ?", (data['code'],))
            else:
                cursor.execute("UPDATE inv SET Count = ? WHERE EAN = ?", (record[0] - 1, data["code"]))

def getAllInv():
    with sqlite3.connect(DATABASE_PATH) as conn:
        cursor = conn.cursor()
        data = cursor.execute("SELECT * FROM inv").fetchall()
    return data
insertIntoInv({'code': '4088600276229', 'product_name': 'Cola original'})
print(getAllInv())