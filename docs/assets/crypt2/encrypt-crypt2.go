package main

import (
    "crypto/aes"
    "crypto/cipher"
    "crypto/rand"
    "crypto/rsa"
    "crypto/sha256"
    "crypto/x509"
    "encoding/base64"
    "encoding/pem"
    "fmt"
    "io"
    "os"
)

func encryptCrypt2(text string, publicPEM []byte) (string, error) {
    block, _ := pem.Decode(publicPEM)
    if block == nil { return "", fmt.Errorf("invalid public key") }
    parsed, err := x509.ParsePKIXPublicKey(block.Bytes)
    if err != nil { return "", err }
    public, ok := parsed.(*rsa.PublicKey)
    if !ok || public.Size() != 384 { return "", fmt.Errorf("RSA-3072 public key required") }
    kid := sha256.Sum256(block.Bytes)
    key, nonce := make([]byte, 32), make([]byte, 12)
    if _, err = io.ReadFull(rand.Reader, key); err != nil { return "", err }
    if _, err = io.ReadFull(rand.Reader, nonce); err != nil { return "", err }
    wrapped, err := rsa.EncryptOAEP(sha256.New(), rand.Reader, public, key, nil)
    if err != nil { return "", err }
    blockCipher, err := aes.NewCipher(key)
    if err != nil { return "", err }
    gcm, err := cipher.NewGCM(blockCipher)
    if err != nil { return "", err }
    out := append([]byte{}, kid[:8]...)
    out = append(out, wrapped...)
    out = append(out, nonce...)
    out = gcm.Seal(out, nonce, []byte(text), []byte("SMProxy crypt2"))
    return "smproxy://crypt2/" + base64.RawURLEncoding.EncodeToString(out), nil
}

func main() {
    if len(os.Args) != 3 { panic("Usage: go run encrypt-crypt2.go crypt2-public.pem URL") }
    public, err := os.ReadFile(os.Args[1]); if err != nil { panic(err) }
    link, err := encryptCrypt2(os.Args[2], public); if err != nil { panic(err) }
    fmt.Println(link)
}
