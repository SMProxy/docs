// Node.js standard library; reads only the public key.
const crypto = require('node:crypto');
const fs = require('node:fs');
function encryptCrypt2(text, publicPem) {
  const publicKey = crypto.createPublicKey(publicPem);
  const spki = publicKey.export({ type: 'spki', format: 'der' });
  const keyId = crypto.createHash('sha256').update(spki).digest().subarray(0, 8);
  const key = crypto.randomBytes(32), nonce = crypto.randomBytes(12);
  const wrapped = crypto.publicEncrypt({ key: publicKey, padding: crypto.constants.RSA_PKCS1_OAEP_PADDING, oaepHash: 'sha256' }, key);
  if (wrapped.length !== 384) throw new Error('SMProxy crypt2 requires its RSA-3072 public key');
  const cipher = crypto.createCipheriv('aes-256-gcm', key, nonce);
  cipher.setAAD(Buffer.from('SMProxy crypt2', 'utf8'));
  const body = Buffer.concat([cipher.update(text, 'utf8'), cipher.final()]);
  return 'smproxy://crypt2/' + Buffer.concat([keyId, wrapped, nonce, body, cipher.getAuthTag()]).toString('base64url');
}
module.exports = { encryptCrypt2 };
if (require.main === module) {
  if (process.argv.length !== 4) throw new Error('Usage: node encrypt-crypt2.js crypt2-public.pem "https://example.com/sub/abc"');
  console.log(encryptCrypt2(process.argv[3], fs.readFileSync(process.argv[2], 'utf8')));
}
