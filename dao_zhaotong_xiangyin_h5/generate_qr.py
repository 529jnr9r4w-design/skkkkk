import qrcode

# 请先将本项目部署到 HTTPS 公网地址，然后把下面地址替换为你的真实链接
WEB_URL = "https://YOUR-DOMAIN.example/dao_zhaotong_xiangyin_h5/"

qr = qrcode.QRCode(version=2, error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=12, border=4)
qr.add_data(WEB_URL)
qr.make(fit=True)
img = qr.make_image(fill_color="#6b2a38", back_color="#f7dbe0")
img.save("dao_zhaotong_xiangyin_qr.png")
print("已生成二维码：dao_zhaotong_xiangyin_qr.png")
