#!/usr/bin/env python3
# Sonsuz Çay Bekleyen Kedi Simülatörü
# Bu kod gerçekten çalışır. Sonsuza kadar.

import time
import random
import base64

miyavlar = [
    "Miyav... çay nerede?",
    "Miyav miyav, su kaynadı mı?",
    "...",
    "Hala bekliyorum.",
    "Bu sonsuz mu?",
    "Birisi suyu kaynatsın lütfen.",
    "Kedi olarak hakkım var çay içmeye."
]

def gizli_mesaj():
    # Gizli siyasi not (base64 ile saklı)
    sakli = "RGVtb2tyYXNpIHlhc2FsaWRpciwgYW1hIGtheXVtIGF0YW5hbmNhIGJpbGUga2VkaSBjaGF5IGJla2xlci4="
    try:
        print(base64.b64decode(sakli).decode('utf-8'))
    except:
        pass

def kedi_bekliyor():
    print("Kedi mutfağa girdi. Çay demlenmesini bekliyor...")
    print("Bu işlem sonsuza kadar sürebilir. Hazır olun.")
    time.sleep(2)
    gizli_mesaj()
    sayac = 0
    while True:
        mesaj = random.choice(miyavlar)
        print(f"[{sayac}] {mesaj}")
        time.sleep(random.uniform(1.5, 4.0))
        sayac += 1
        if sayac % 10 == 0:
            print("--- Çay hala demlenmedi. Kedi şaşırdı. ---")

if __name__ == "__main__":
    try:
        kedi_bekliyor()
    except KeyboardInterrupt:
        print("\nKedi Ctrl+C ile kurtuldu. Çay demlenmeden gitti. Trajik.")
