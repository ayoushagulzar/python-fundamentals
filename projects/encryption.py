import random
import string

chars = " " + string.punctuation + string.digits + string.ascii_letters
chars = list(chars)
key = chars.copy()

random.shuffle(key)

# print(f"chars: {chars}")
# print(f"Key: {key}")

#ENCRYPT
print("\n--- ENCRYPTION ---")
plain_text = input ("Enter a message to encrypt: ")
cipher_text = ""

for letter in plain_text:
    if letter in chars:
        index = chars.index(letter)
        cipher_text += key[index]
    else:
        cipher_text += letter

print(f"Original Message: {plain_text}")  
print(f"Encrypted Message: {cipher_text}")    

#DECRYPT
print("\n--- DECRYPTION ---")
cipher_text = input ("Enter a message to decrypt: ")
plain_text = ""

for letter in cipher_text:
    if letter in key:
        index = key.index(letter)
        plain_text += chars[index]
    else:
        plain_text+=letter    

print(f"Encrypted Message: {cipher_text}") 
print(f"Decrypted Message: {plain_text}")  