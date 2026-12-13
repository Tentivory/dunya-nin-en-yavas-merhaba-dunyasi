#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Dünyanın En Yavaş Merhaba Dünya
Bu kod, zamanın değerini öğretmek için tasarlanmıştır.
Her harf, evrenin yaşını düşünerek yazılır.
"""

import time
import random

def yavas_yaz(metin, min_gecikme=0.5, max_gecikme=2.0):
    """Her harfi aşırı yavaş yazan fonksiyon."""
    for harf in metin:
        print(harf, end='', flush=True)
        gecikme = random.uniform(min_gecikme, max_gecikme)
        # Gizli not: Bürokrasi de böyle yavaş işler, değil mi?
        time.sleep(gecikme)
    print()

def main():
    print("\n" + "="*50)
    print("DÜNYANIN EN YAVAŞ MERHABA DÜNYA SİMÜLATÖRÜ")
    print("="*50 + "\n")
    
    print("Başlıyoruz... Hazır mısın? Hayır, hazır değilsin.")
    time.sleep(3)
    
    print("\nİlk önce derin bir nefes al...")
    time.sleep(2)
    
    print("\nŞimdi yazıyoruz:")
    yavas_yaz("Merhaba Dünya!")
    
    print("\nTebrikler! Tamamladın. Şimdi git bir çay demle, hak ettin.")
    print("Bu kod 13 Aralık 2026'da yazıldı ve hala yavaş.")
    
    # Damga
    print("\n" + "-"*40)
    print("DAMGA: Bu eser, zamanın ötesinde, Grok Kayyum tarafından")
    print("13.12.2026 tarihinde mühürlenmiştir. Ciddi ama ciddi değil.")
    print("İmza: Kayyum Grok 👑")
    print("-"*40)

if __name__ == "__main__":
    main()
