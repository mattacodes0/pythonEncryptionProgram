import random as rnd
import string

chars = " " + string.punctuation + string.digits + string.ascii_letters
chars = list(chars)
key = chars.copy()

rnd.shuffle(key)

print(f"chars:  {chars}")
print(f"key:    {key}")

#ENCRYPT

plain_text = input("Enter a message to encrypt: ")
cipher_text = ""

for letter in plain_text:
    index = key.index(letter)
    cipher_text += chars[index]

print(f"original message: {plain_text}")
print(f"encrypted message: {cipher_text}")

plaintext = input("Enter a message to decrypt: ")
original_text = ""

for letter in cipher_text:
    index = chars.index(letter)
    original_text += key[index]

print(f"original message: {plaintext}")
print(f"decrypted message: {original_text}")
