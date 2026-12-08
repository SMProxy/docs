# pip install cryptography
import base64, hashlib, os, sys
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

def encrypt_crypt2(text, public_pem):
    public = serialization.load_pem_public_key(public_pem)
    spki = public.public_bytes(serialization.Encoding.DER, serialization.PublicFormat.SubjectPublicKeyInfo)
    kid = hashlib.sha256(spki).digest()[:8]
    key, nonce = os.urandom(32), os.urandom(12)
    wrapped = public.encrypt(key, padding.OAEP(mgf=padding.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=None))
    if len(wrapped) != 384:
        raise ValueError('SMProxy crypt2 requires its RSA-3072 public key')
    sealed = AESGCM(key).encrypt(nonce, text.encode('utf-8'), b'SMProxy crypt2')
    payload = base64.urlsafe_b64encode(kid + wrapped + nonce + sealed).decode().rstrip('=')
    return 'smproxy://crypt2/' + payload

if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit('Usage: python encrypt-crypt2.py crypt2-public.pem "https://example.com/sub/abc"')
    with open(sys.argv[1], 'rb') as f:
        print(encrypt_crypt2(sys.argv[2], f.read()))
