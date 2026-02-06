import socket
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad

KEY = b'ThisIsASecretKey'   # 16 bytes AES key
IV = b'ThisIsAnIV123456'    # 16 bytes IV

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(('localhost', 9999))
server.listen(1)

print("🔐 Server listening on port 9999...")

conn, addr = server.accept()
print(f"Connected to {addr}")

encrypted_data = conn.recv(1024)

cipher = AES.new(KEY, AES.MODE_CBC, IV)
decrypted_data = unpad(cipher.decrypt(encrypted_data), AES.block_size)

print("🔓 Decrypted Message:", decrypted_data.decode())

conn.close()
