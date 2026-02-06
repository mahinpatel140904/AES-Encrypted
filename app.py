from flask import Flask, render_template, request
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

app = Flask(__name__)

KEY = b'ThisIsASecretKey'   # 16 bytes
IV = b'ThisIsAnIV123456'    # 16 bytes

@app.route("/", methods=["GET", "POST"])
def index():
    encrypted = decrypted = ""

    if request.method == "POST":
        message = request.form["message"]

        cipher = AES.new(KEY, AES.MODE_CBC, IV)
        encrypted_bytes = cipher.encrypt(pad(message.encode(), AES.block_size))
        encrypted = encrypted_bytes.hex()

        cipher = AES.new(KEY, AES.MODE_CBC, IV)
        decrypted = unpad(cipher.decrypt(bytes.fromhex(encrypted)), AES.block_size).decode()

    return render_template("index.html", encrypted=encrypted, decrypted=decrypted)

if __name__ == "__main__":
    app.run(debug=True)
