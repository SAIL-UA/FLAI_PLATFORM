import qrcode

# The URL for your FLAI Platform
url = "http://20.83.176.95"

# simple QR code
# img = qrcode.make('http://20.83.176.95')

# Create the QR code object
qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_H, # High error correction is better for colors
    box_size=10,
    border=4,
)
qr.add_data(url)
qr.make(fit=True)

# Generate the image with a red "fill" and white background
# This 'fill_color' and 'back_color' method is the most compatible way
img = qr.make_image(fill_color="#9E1B32", back_color="white")


img.save("flai_platform_qr.png")