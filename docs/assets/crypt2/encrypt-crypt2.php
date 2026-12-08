<?php
// PHP 8.5+ with OpenSSL: the final parameter explicitly selects OAEP SHA-256.
function encryptCrypt2(string $text, string $publicPem): string {
    $public = openssl_pkey_get_public($publicPem);
    if ($public === false) throw new RuntimeException('Invalid public key');
    $details = openssl_pkey_get_details($public);
    if ($details === false || $details['type'] !== OPENSSL_KEYTYPE_RSA || $details['bits'] !== 3072) {
        throw new RuntimeException('RSA-3072 public key required');
    }
    $spki = base64_decode(preg_replace('/-----[^-]+-----|\s/', '', $details['key']), true);
    $kid = substr(hash('sha256', $spki, true), 0, 8);
    $key = random_bytes(32); $nonce = random_bytes(12);
    if (!openssl_public_encrypt($key, $wrapped, $public, OPENSSL_PKCS1_OAEP_PADDING, 'sha256')) {
        throw new RuntimeException('RSA encryption failed');
    }
    $body = openssl_encrypt($text, 'aes-256-gcm', $key, OPENSSL_RAW_DATA, $nonce, $tag, 'SMProxy crypt2', 16);
    if ($body === false) throw new RuntimeException('AES encryption failed');
    return 'smproxy://crypt2/' . rtrim(strtr(base64_encode($kid . $wrapped . $nonce . $body . $tag), '+/', '-_'), '=');
}
if ($argc !== 3) throw new RuntimeException('Usage: php encrypt-crypt2.php crypt2-public.pem URL');
echo encryptCrypt2($argv[2], file_get_contents($argv[1])) . PHP_EOL;
