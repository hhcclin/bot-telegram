import os
import time
import random
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler
import telebot
from telebot.types import BotCommand

# 1. Cấu hình cơ bản
TOKEN = '7853424419:AAG4K8hnKo8Bpp3hRaQ4HxXtcmsKpUtlDq8'
GROUP_ID = -5371067822  # Thay bằng ID nhóm của bạn (gõ /layid trong nhóm để lấy)
THOI_GIAN_LAP = 30        # 180 giây = 3 phút

bot = telebot.TeleBot(TOKEN)

# 2. Hai nội dung để bot chọn ngẫu nhiên
NOI_DUNG_MAU = [
    " **#PHIÊN** - CON",
    " **#PHIÊN** - CÁI"
]

# 3. Cấu hình Menu khi khách nhắn riêng cho bot
DICH_VU = {
    "lienhe": {
        "menu": "Phiên sau con",
        "noidung": "hên xui"
    },
    "dichvu1": {
        "menu": "Phiên sau cái",
        "noidung": "hên xuiii"
    }
}

bot.set_my_commands([BotCommand(cmd, info["menu"]) for cmd, info in DICH_VU.items()])

@bot.message_handler(commands=['layid'])
def lay_id_nhom(message):
    bot.reply_to(message, f"🆔 ID nhóm: `{message.chat.id}`", parse_mode="Markdown")

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "🤝 Chào mừng quý đối tác! Bấm vào nút **Menu** bên dưới để xem thông tin.", parse_mode="Markdown")

@bot.message_handler(commands=list(DICH_VU.keys()))
def tra_loi_dich_vu(message):
    cmd = message.text.lstrip('/').split('@')[0]
    if cmd in DICH_VU:
        bot.reply_to(message, DICH_VU[cmd]["noidung"], parse_mode="Markdown")

# Luồng tự động nhắn ngẫu nhiên kèm số thứ tự tăng dần 24/24
def tu_dong_nhan_ngau_nhien():
    so_thu_tu = 65463215
    while True:
        try:
            if GROUP_ID != -1001234567890:
                # Chọn ngẫu nhiên 1 trong 2 nội dung
                noi_dung_chon = random.choice(NOI_DUNG_MAU)
                
                # Ghép số thứ tự vào đầu tin nhắn (Ví dụ: "1 ⚪ TRẮNG...")
                tin_nhan = f"**{so_thu_tu}** {noi_dung_chon}"
                
                bot.send_message(GROUP_ID, tin_nhan, parse_mode="Markdown")
                
                # Tăng số thứ tự cho lần gửi tiếp theo
                so_thu_tu += 1
        except Exception as e:
            print("Lỗi gửi tin nhắn:", e)
        time.sleep(THOI_GIAN_LAP)

# Giữ kết nối 24/7 trên Render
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
threading.Thread(target=tu_dong_nhan_ngau_nhien, daemon=True).start()

print("Bot đang chạy ngẫu nhiên theo số thứ tự 24/24...")
bot.infinity_polling()
