#from kyber_py.kyber import Kyber512, Kyber768, Kyber1024
# ML_KEM = {
#     "ML-KEM-512": Kyber512,
#     "ML-KEM-768": Kyber768,
#     "ML-KEM-1024": Kyber1024,
# }
from cryptography.hazmat.primitives.asymmetric.mlkem import MLKEM768PrivateKey,MLKEM1024PrivateKey

class MLKEM:
    def __init__(
        self,
        private_key_class,
        public_key_size,
        secret_key_size,
        ciphertext_size,
        shared_secret_size,
    ):
        self.private_key_class = private_key_class

        # Standardized ML-KEM sizes
        self.public_key_size = public_key_size
        self.secret_key_size = secret_key_size
        self.ciphertext_size = ciphertext_size
        self.shared_secret_size = shared_secret_size

    def keygen(self):
        private_key = self.private_key_class.generate()
        public_key = private_key.public_key()

        return public_key, private_key

    def encaps(self, public_key):
        return public_key.encapsulate()

    def decaps(self, private_key, ciphertext):
        return private_key.decapsulate(ciphertext)
    
ML_KEM = {
    "ML-KEM-768": MLKEM(
        private_key_class=MLKEM768PrivateKey,
        public_key_size=1184,
        secret_key_size=2400,
        ciphertext_size=1088,
        shared_secret_size=32,
    ),

    "ML-KEM-1024": MLKEM(
        private_key_class=MLKEM1024PrivateKey,
        public_key_size=1568,
        secret_key_size=3168,
        ciphertext_size=1568,
        shared_secret_size=32,
    ),
}