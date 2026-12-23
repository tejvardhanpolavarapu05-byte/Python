#building a QRCode Scanner using Python

import pyqrcode
import png

#give your link for which qrcode to be created
link = "https://github.com/tejvardhanpolavarapu05-byte"
qr = pyqrcode.create(link)
print(qr)
qr.png("myqr.png",scale=15)
