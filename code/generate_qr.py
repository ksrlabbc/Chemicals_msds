import os
import qrcode

REPO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WEBPAGE_URL = "https://ksrlabbc.github.io/Chemicals_msds/"

QR_DIR = os.path.join(REPO_DIR, "qr")
os.makedirs(QR_DIR, exist_ok=True)

qr = qrcode.QRCode(
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=12,
    border=4
)
qr.add_data(WEBPAGE_URL)
qr.make(fit=True)

img = qr.make_image(fill_color="black", back_color="white")
img.save(os.path.join(QR_DIR, "Chemical_Documents_QR.png"))

print("QR code generated successfully.")
