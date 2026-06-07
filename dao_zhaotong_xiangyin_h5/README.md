# 道昭通｜“相因”AR方言互动H5原型

## 文件说明
- `index.html`：方案C风格的微信扫码H5界面，已使用你提供的海报PNG图层。
- `assets/`：海报图层素材。
- `app.py`：Python Flask 本地演示程序。
- `generate_qr.py`：部署到公网后生成微信可扫码二维码的脚本。
- `dao_zhaotong_xiangyin_qr_placeholder.png`：占位二维码示意。

## 交互内容
- 固定元素：背景、Logo、文字、方言大字、底部说明等。
- 动效元素：骑鹿佣、浮云、摊主。
- 功能按钮：开始识别、演示动效、播放示范、重置界面。
- “开始识别”在部分微信浏览器中可能无法调用网页语音识别，正式小程序应接入微信录音 + 云端语音识别接口。

## 本地运行
```bash
pip install flask qrcode pillow
python app.py
```
电脑和手机连接同一Wi-Fi后，手机访问电脑局域网IP地址，例如：
`http://192.168.1.8:5000`

## 生成真正可微信扫码打开的二维码
1. 将整个文件夹部署到 HTTPS 公网环境，例如 GitHub Pages、Netlify、腾讯云静态网站。
2. 修改 `generate_qr.py` 中的 `WEB_URL` 为真实地址。
3. 运行：
```bash
python generate_qr.py
```
4. 生成的 `dao_zhaotong_xiangyin_qr.png` 即可用于海报或论文展示。
