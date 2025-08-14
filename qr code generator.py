import qrcode as qr
from PIL import Image

qr= qr.QRCode(version=1,error_correction=qr.constants.ERROR_CORRECT_H,
              box_size=10,border=4,)

qr.add_data(input("enter url"))
qr.make(fit=True)
img=qr.make_image(fill_color="black",back_color="white")
img.save("wscube.web.png")



