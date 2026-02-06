import socket
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad

KEY = b'ThisIsASecretKey'   # Same key as server
IV = b'ThisIsAnIV123456'

message = "Secure AES Message Transfer"

cipher = AES.new(KEY, AES.MODE_CBC, IV)
encrypted_data = cipher.encrypt(pad(message.encode(), AES.block_size))

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('localhost', 9999))

client.send(encrypted_data)
client.close()

print("🔒 Encrypted message sent!")
