import os
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler
import telebot
from telebot.types import BotCommand

# 1. Dán mã Token mới của bạn vào đây
TOKEN = '7853424419:AAG4K8hnKo8Bpp3hRaQ4HxXtcmsKpUtlDq8'
bot = telebot.TeleBot(TOKEN)

# 2. Danh sách 13 dịch vụ của bạn
DICH_VU = {
    "St_GDNEW1": {
        "menu": "KHỞI TẠO GIAO DỊCH 115$ +15%",
        "noidung": "⏳ Đang khởi tạo giao dịch..

📝 Chi tiết: ⚡️GD 100$ 💰Chiết Khấu 15%
📍 Địa chỉ nhận ví Binace: USDT/ ERC20
0x8965bd4a8e42d75c762a2316788e5c57f8928b49
Đối tác gửi địa chỉ ví WEB 3, OKX: USDT/ SEPOLIA
✏️ 0x.........
Để đồng ý các điều khoản chính sách dịch vụ đã trao đổi trước & cam kết thực hiện theo đúng quy trình NHẬN và CHUYỂN"
    },
    "St_GDNEW2": {
        "menu": "KHỞI TẠO GIAO DỊCH 230$ +15%",
        "noidung": "⏳ Đang khởi tạo giao dịch..

📝 Chi tiết: ⚡️GD 200$ 💰Chiết Khấu 15%
📍 Địa chỉ nhận ví Binace: USDT/ ERC20
0x8965bd4a8e42d75c762a2316788e5c57f8928b49
Đối tác gửi địa chỉ ví WEB 3, OKX: USDT/ SEPOLIA
✏️ 0x.........

Để đồng ý các điều khoản chính sách dịch vụ đã trao đổi trước & cam kết thực hiện theo đúng quy trình NHẬN và CHUYỂN"
    }
}
    

danh_sach_lenh = [BotCommand(cmd, info["menu"]) for cmd, info in DICH_VU.items()]
bot.set_my_commands(danh_sach_lenh)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    text = (
        "Uy Tín – Minh Bạch – Đúng Hẹn !!
✅ Rõ ràng ngay từ đầu: Mọi thông tin, điều khoản và chi phí đều được công khai, không phát sinh ẩn phí.
✅ Trách nhiệm & Bảo mật: Cam kết bảo vệ tuyệt đối thông tin đối tác và đồng hành xử lý mọi vấn đề 24/7.
✅ Hợp tác bền vững: Đặt chữ Tín và quyền lợi song phương lên hàng đầu trong mọi giao dịch.

MENU👇"
    )
    bot.reply_to(message, text, parse_mode="Markdown")

@bot.message_handler(commands=list(DICH_VU.keys()))
def tra_loi_dich_vu(message):
    cmd = message.text.lstrip('/').split('@')[0]
    if cmd in DICH_VU:
        bot.reply_to(message, DICH_VU[cmd]["noidung"])

# Tạo cổng Web ảo để chạy miễn phí 100% trên Render Web Service
class KeepAliveHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Bot is running!")

def run_web():
    port = int(os.environ.get("PORT", 8080))
    server = HTTPServer(("0.0.0.0", port), KeepAliveHandler)
    server.serve_forever()

threading.Thread(target=run_web, daemon=True).start()

print("Bot đã đồng bộ Menu và đang hoạt động...")
bot.infinity_polling()
