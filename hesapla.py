# Bu fonksiyon, işlemi dosyaya kaydeder.
def gecmise_kaydet(islem_metni):
    """
    Verilen bir metni 'hesap_gecmisi.txt' dosyasının sonuna ekler.
    'a' modu: 'append' (ekle) anlamına gelir. Dosya yoksa oluşturur.
    'encoding='utf-8'': Türkçe karakter (ğ, ş, ü vb.) desteği için önemlidir.
    """
    try:
        # 'a' modu (append) ile dosyayı aç
        with open("hesap_gecmisi.txt", "a", encoding="utf-8") as dosya:
            # İşlemi ve ardından yeni bir satır karakterini dosyaya yaz
            dosya.write(islem_metni + "\n")

    except IOError as e:
        print(f"Dosyaya yazarken bir hata oluştu: {e}")

# Ana hesap makinesi fonksiyonu
def hesap_makinesi():
    print("Hesap Makinesi (Çıkmak için 'q' tuşuna basın)")
    while True:
        try:
            girdi1 = input("Birinci sayı: ")
            if girdi1.lower() == 'q':
                break # Döngüden çık

            sayi1 = float(girdi1)

            op = input("İşlem (+, -, *, /): ")
            if op.lower() == 'q':
                break # Döngüden çık

            girdi2 = input("İkinci sayı: ")
            if girdi2.lower() == 'q':
                break # Döngüden çık

            sayi2 = float(girdi2)

            sonuc = 0
            if op == '+':
                sonuc = sayi1 + sayi2
            elif op == '-':
                sonuc = sayi1 - sayi2
            elif op == '*':
                sonuc = sayi1 * sayi2
            elif op == '/':
                if sayi2 == 0:
                    print("Hata: Sıfıra bölme!")
                    continue # Döngüye baştan başla
                sonuc = sayi1 / sayi2
            else:
                print("Geçersiz işlem.")
                continue # Döngüye baştan başla

            # 1. Sonucu ekrana yazdır
            print(f"Sonuç: {sonuc}")

            # 2. Kaydedilecek metni formatla
            kayit_metni = f"{sayi1} {op} {sayi2} = {sonuc}"

            # 3. Fonksiyonu çağırarak dosyaya kaydet
            gecmise_kaydet(kayit_metni)

        except ValueError:
            print("Hata: Lütfen geçerli sayılar girin.")
        except Exception as e:
            print(f"Beklenmedik bir hata oluştu: {e}")

        print("-" * 20) # Ayraç

# Programı çalıştır
if __name__ == "__main__":
    hesap_makinesi()