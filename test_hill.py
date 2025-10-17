from hill_cipher import HillCipher

h = HillCipher()

cases = [
    ('HELP', 'HILL'),
    ('fogo', 'base')
]

for texto, chave in cases:
    print('\n--- Testing:', texto, chave)
    enc = h.criptografar(texto, chave)
    print('Encrypted -> texto_cifrado:', enc.get('texto_cifrado'))
    print('Matrix key:', enc.get('matriz_chave'))
    dec = h.descriptografar(enc.get('texto_cifrado'), chave)
    print('Decryption result:', dec)
    if isinstance(dec, dict) and dec.get('sucesso') is False:
        print('Decryption error message:', dec.get('erro'))
    else:
        print('Recovered original:', dec.get('texto_original'))
