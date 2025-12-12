import cv2
from pyzbar import pyzbar


def detectandDecode(imagePath):
    image = cv2.imread(imagePath)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    barcodes = pyzbar.decode(gray)
    print(barcodes)
    for barcode in barcodes:
        barcodeData = barcode.data.decode('utf-8')
        barcodeType = barcode.type

        print(f"barcodeType: {barcodeType}")
        print(f"barcodeData: {barcodeData}")
        return barcodeData

def detectandDecodeFrame(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    barcodes = pyzbar.decode(gray)
    print(barcodes)
    for barcode in barcodes:
        barcodeData = barcode.data.decode('utf-8')
        barcodeType = barcode.type

        print(f"barcodeType: {barcodeType}")
        print(f"barcodeData: {barcodeData}")
        return barcodeData