from cryptography.fernet import Fernet

# Wczytanie klucza
with open("key.key", "rb") as f:
    key = f.read()

cipher = Fernet(key)

# Wczytanie zaszyfrowanego pliku
with open("test.enc", "rb") as f:
    zaszyfrowane = f.read()

# Odszyfrowanie
odszyfrowane = cipher.decrypt(zaszyfrowane)

# Zapis wyniku
with open("tekst_odszyfrowany.txt", "wb") as f:
    f.write(odszyfrowane)

print("Plik został odszyfrowany.")