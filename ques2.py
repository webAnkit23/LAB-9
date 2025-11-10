encrypt = lambda text : ''.join(chr(ord(ch) + 3) for ch in text)
decrypt = lambda text : ''.join(chr(ord(ch) - 3) for ch in text)

text = input("enter text : ")

encrypt_text = encrypt(text)
print(encrypt_text)

print(decrypt(encrypt_text))


