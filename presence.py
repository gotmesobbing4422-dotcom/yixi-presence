from pypresence import Presence
import time
import threading
import pystray
from PIL import Image

CLIENT_ID = "1479294488005574666"

def discord_presence():
    RPC = Presence(CLIENT_ID)
    RPC.connect()

    RPC.update(
        details="The Ado of Voice Synths",
        state="IT'S A FLAVOR FOLEY!!!",
        large_image="yixi",
        large_text="The Ado of Voice Synths",
        start=time.time()
    )

    while True:
        time.sleep(15)

def quit_app(icon, item):
    icon.stop()
    exit()

def create_tray():
    image = Image.open("icon.png")  # tray icon image
    menu = pystray.Menu(
        pystray.MenuItem("Quit Yi Xi", quit_app)
    )

    icon = pystray.Icon("YiXi", image, "Yi Xi {SYNTHV}", menu)
    icon.run()

threading.Thread(target=discord_presence, daemon=True).start()

create_tray()