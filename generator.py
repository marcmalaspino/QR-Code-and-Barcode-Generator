import os

import qrcode
from barcode import Code128
from barcode.errors import BarcodeError
from barcode.writer import ImageWriter


DEFAULT_BOX_SIZE = 10
MAX_BOX_SIZE = 40
MAX_BATCH = 100

#Turn the size filed's text into a valid box size (1 to 40).
def parse_box_size(value):
    value = str(value).strip()
    if value =="":
        return DEFAULT_BOX_SIZE
    if not value.isdigit() or not 1<= int(value) <= MAX_BOX_SIZE:
        raise ValueError(f"Size must be a whole number from 1 to {MAX_BOX_SIZE}.")

    return int(value)

#Validate the inputs shared by QR codes and barcodes.
def check_inputs(text, folder, filename):
    if not text.strip():
        raise ValueError("Text or URL is required.")
    if not folder or not filename:
        raise ValueError("Both the location and filename are required.")
    if not os.path.isdir(folder):
        raise ValueError(f"Folder does not exist: {folder}")
    if os.path.basename(filename) != filename:
        raise ValueError("File name cannot contain slashes.")


#Create a QR code .PNG and return the path it was saved to.
def make_qr(text, folder, filename, box_size=DEFAULT_BOX_SIZE, overwrite=False):
    check_inputs(text, folder, filename)
    box_size = parse_box_size(box_size)
    path = os.path.join(folder, filename + ".png")
    if os.path.exists(path) and not overwrite:
        raise FileExistsError(path)
    qr = qrcode.QRCode(version=1, box_size=box_size, border=5)
    qr.add_data(text)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    img.save(path)

    return path


#Create a Code 128 barcode .PNG and return the path used.
def make_barcode(text, folder, filename, overwrite=False):
    check_inputs(text, folder, filename)
    path = os.path.join(folder, filename + ".png")
    if os.path.exists(path) and not overwrite:
        raise FileExistsError(path)
    try:
        code = Code128(text, writer = ImageWriter())
    except BarcodeError as e:
        raise ValueError(f"This text can't be made into a Code 128 barcode: {e}")
    
    return code.save(os.path.join(folder, filename))

#Read a text file and return its non-blank lines.
def read_entries(list_path):
    with open(list_path, encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]

#Make one code per entry, named code_001.png, code_002.png,...
#Returns (created, skipped). Existing files are skipped, never overwritten.
def make_batch(entries, kind, folder, box_size=DEFAULT_BOX_SIZE):
    if kind not in ("QR Code", "Barcode"):
        raise ValueError("Please choose a code type: QR Code or Barcode.")
    if not entries:
        raise ValueError("The file has no entries.")
    if len(entries) > MAX_BATCH:
        raise ValueError(f"Batch is limited to {MAX_BATCH} entries.")
    if not os.path.isdir(folder):
        raise ValueError(f"Folder does not exist: {folder}")
    box_size = parse_box_size(box_size)

    created = []
    skipped = []

    for number, entry in enumerate(entries, start=1):
        filename = f"code_{number:03d}"
        try:
            if kind == "QR Code":
                created.append(make_qr(entry, folder, filename, box_size))
            else:
                created.append(make_barcode(entry, folder, filename))
        except FileExistsError:
            skipped.append((number, entry, "file already exists"))
        except ValueError as e:
            skipped.append((number, entry, str(e)))

    return created, skipped


