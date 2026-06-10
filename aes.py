from cryptography.fernet import Fernet

#generowanie klucza
key = Fernet.generate_key()

#zapis klucza do pliku
with open("key.key", 'wb')as f:
    f.write(key)

cipher = Fernet(key)

# Odczyt pliku tekstowego
with open("test.txt", "rb") as f:
    dane = f.read()

# Szyfrowanie pliku
enc = cipher.encrypt(dane)

# Zapis zaszyfrowanego pliku
with open("test.enc", "wb") as f:
    f.write(enc)

print("Plik został zaszyfrowany.")