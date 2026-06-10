from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import serialization

#Generowanie klucza prywatnego
private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=1024,
)

#Generowanie klucza publicznego
public_key = private_key.public_key()

#Zapisanie klucza prywatnego do pliku
with open("private_key.pem", "wb") as f:
    f.write(
        private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=serialization.NoEncryption()
        )
    )
#Zapisanie klucza publicznego do pliku
with open("public_key.pem", "wb") as f:
    f.write(
        public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        )
    )
print("Wygenerowano klucze")


from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding

#załadowanie klucza prywatnego
with open("private_key.pem", "rb") as f:
    private_key = serialization.load_pem_private_key(
        f.read(),
        password=None
    )

#Wczytanie pliku do podpisania
with open("test.txt", "rb") as f:
    data = f.read()

#Podpis cyfrowy
signature = private_key.sign(
    data,
    padding.PSS(
        mgf=padding.MGF1(hashes.SHA256()),
        salt_length=padding.PSS.MAX_LENGTH
    ),
    hashes.SHA256()
)
#Zapisanie podpisanego pliku
with open("test.sig", "wb") as f:
    f.write(signature)

print("Plik został podpisany.")