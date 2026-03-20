import os
import subprocess
import time
import sys
import threading
import http.server
import socketserver
import re

def install_package(package):
    print(f"📦 {package} o'rnatilmoqda...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", package])

try:
    from pyngrok import ngrok, conf
except ImportError:
    install_package("pyngrok")
    from pyngrok import ngrok, conf

# --- SOZLAMALAR ---
PORT = 8000
WEBAPP_DIR = "webapp"
REPLY_KEYBOARD_PATH = "keyboards/reply.py"

def start_webapp_server():
    """Veb-ilovani local serverda ishga tushirish"""
    class Handler(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, directory=WEBAPP_DIR, **kwargs)
        
        def end_headers(self):
            self.send_header('ngrok-skip-browser-warning', 'any')
            super().end_headers()
    
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        print(f"✅ WebApp Server ishga tushdi: http://localhost:{PORT}")
        httpd.serve_forever()

def update_bot_url(url):
    """keyboards/reply.py faylidagi URLni yangilash"""
    print(f"🔄 Bot sozlamalari yangilanmoqda: {url}")
    if not os.path.exists(REPLY_KEYBOARD_PATH):
        print(f"❌ Xatolik: {REPLY_KEYBOARD_PATH} topilmadi!")
        return False
        
    with open(REPLY_KEYBOARD_PATH, 'r', encoding='utf-8') as f:
        content = f.read()

    # URLni almashtirish
    new_content = re.sub(r'web_app_url = ".*"', f'web_app_url = "{url}"', content)

    with open(REPLY_KEYBOARD_PATH, 'w', encoding='utf-8') as f:
        f.write(new_content)
    print("✅ keyboards/reply.py yangilandi!")
    return True

def main():
    print("\n🚀 'One-Click' Start skripti ishga tushdi.")
    
    # 1. Web serverni alohida oqimda yoqish
    server_thread = threading.Thread(target=start_webapp_server, daemon=True)
    server_thread.start()
    
    time.sleep(1)

    # 2. Ngrok tunnelini yoqish
    print("🌐 Tunnel ochilmoqda...")
    try:
        public_url = ngrok.connect(PORT).public_url
        print(f"🌍 Tashqi URL: {public_url}")
        
        # 3. URLni bot kodiga yozish
        if update_bot_url(public_url):
            # 4. Botni ishga tushirish
            print("\n🤖 Bot ishga tushmoqda... (main.py)")
            print("🛑 To'xtatish uchun Ctrl+C bosing.\n")
            subprocess.run([sys.executable, "main.py"])
            
    except Exception as e:
        print(f"\n❌ Ngrok xatoligi: {e}")
        print("\nSizga ngrok AuthToken kerak bo'lishi mumkin.")
        print("1. https://dashboard.ngrok.com saytidan ro'yxatdan o'ting.")
        print("2. Tokenni quyidagi buyruq bilan qo'shing:")
        print("   python3 -m pyngrok config add-authtoken <SIZNING_TOKENINGIZ>")
    finally:
        print("\n🛑 To'xtatilmoqda...")
        ngrok.kill()

if __name__ == "__main__":
    main()
