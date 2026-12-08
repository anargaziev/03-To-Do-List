print("1 - Görev ekle")
print("2 - Görevleri göster")
print("3 - Çıkış")
secim = input("Seçiminizi yapın: ")
print("Seçiminiz:", secim)
if secim == "1":
    print("Görev ekleme seçildi")
elif secim == "2":
    print("Görevler gösterilecek")
elif secim == "3":
    print("Çıkış yapılıyor")
else:
    print("Geçersiz seçim")