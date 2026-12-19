from flask import Flask, request

app = Flask(__name__)

USERS = {
    "admin": "admin123",
    "icaro": "senha_segura"
}

@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username")
    password = request.form.get("password")

    # VULNERABILIDADE: concatenação direta da entrada do usuário (SQL Injection)
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"

    print(f"[DEBUG] Query executada: {query}")

    if username in USERS and USERS[username] == password:
        return "Login realizado com sucesso"
    return "Credenciais inválidas", 401

if __name__ == "__main__":
    app.run(debug=True)
