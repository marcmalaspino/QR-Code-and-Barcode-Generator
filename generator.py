import os

import qrcode
from barcode import Code128
from barcode.writer import ImageWriter


#Create a QR code .PNG and return the path it was saved to.
def make_qr(text, folder, filename, box_size=10):
    path = os.path.join(folder, filename + ".png")
    qr = qrcode.QRCode(version=1, box_size=box_size, border=5)
    qr.add_data(text)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    img.save(path)

    return path


#Create a Code 128 barcode .PNG and return the path used.
def make_barcode(text, folder, filename):
    path = os.path.join(folder, filename + ".png")
    code = Code128(text, writer = ImageWriter())
    code.save(path)

    return path


