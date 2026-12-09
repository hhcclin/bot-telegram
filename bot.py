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
    "command": {
        "menu": "☎️ Liên Hệ Đặt Xe",
        "noidung": "☎️ Hotline / Zalo đặt xe 24/7: 09xx.xxx.xxx\nLưu ý: Không nhận hành lý | Trả trước 50% | Đặt trước 2 ngày."
    },
    "command1": {
        "menu": "Chinatown / Sihanouk",
        "noidung": "📍 Tuyến: Chinatown / Sihanouk\n💰 Giá dịch vụ: 800$ (Bao gồm phí cầu đường)"
    },
    "command2": {
        "menu": "Tam Thái Tử",
        "noidung": "📍 Tuyến: Tam Thái Tử\n💰 Giá dịch vụ: 850$"
    },
    "command3": {
        "menu": "Tam Thái Tử Long Bình",
        "noidung": "📍 Tuyến: Tam Thái Tử Long Bình\n💰 Giá dịch vụ: 750$"
    },
    "command4": {
        "menu": "Kim Sa 2",
        "noidung": "📍 Tuyến: Kim Sa 2\n💰 Giá dịch vụ: 700$"
    },
    "command5": {"menu": "Tên tuyến 5", "noidung": "📍 Tuyến 5\n💰 Giá dịch vụ: ..."},
    "command6": {"menu": "Tên tuyến 6", "noidung": "📍 Tuyến 6\n💰 Giá dịch vụ: ..."},
    "command7": {"menu": "Tên tuyến 7", "noidung": "📍 Tuyến 7\n💰 Giá dịch vụ: ..."},
    "command8": {"menu": "Tên tuyến 8", "noidung": "📍 Tuyến 8\n💰 Giá dịch vụ: ..."},
    "command9": {"menu": "Tên tuyến 9", "noidung": "📍 Tuyến 9\n💰 Giá dịch vụ: ..."},
    "command10": {"menu": "Tên tuyến 10", "noidung": "📍 Tuyến 10\n💰 Giá dịch vụ: ..."},
    "command11": {"menu": "Tên tuyến 11", "noidung": "📍 Tuyến 11\n💰 Giá dịch vụ: ..."},
    "command12": {"menu": "Tên tuyến 12", "noidung": "📍 Tuyến 12\n💰 Giá dịch vụ: ..."}
}

danh_sach_lenh = [BotCommand(cmd, info["menu"]) for cmd, info in DICH_VU.items()]
bot.set_my_commands(danh_sach_lenh)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    text = (
        "Chào mừng bạn đến với XE DỊCH VỤ | CAMBODIA - VIETNAM 🚗\n\n"
        "👉 Vui lòng bấm vào nút **Menu** ở góc dưới bên trái màn hình để chọn khu vực và xem báo giá chi tiết."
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
