from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding

# Wczytanie klucza publicznego
with open("public_key.pem", "rb") as f:
    public_key = serialization.load_pem_public_key(f.read())

# Wczytanie danych (TEGO SAMEGO pliku co przy podpisie)
with open("test.txt", "rb") as f:
    data = f.read()

# Wczytanie podpisu
with open("test.sig", "rb") as f:
    signature = f.read()

# Weryfikacja podpisu
try:
    public_key.verify(
        signature,
        data,
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256()
    )
    print("Podpis poprawny.")
except InvalidSignature:
    print("Podpis niepoprawny.")