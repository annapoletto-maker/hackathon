from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse

app = Flask(__name__)

@app.route("/bot", methods=["POST"])
def bot():
    texto = request.form.get("Body", "").lower()
    resp = MessagingResponse()
    msg = resp.message()

    if "bueiro" in texto or "entupido" in texto:
        msg.body("📍 Risco anotado! Qual a rua exata? Vamos avisar a prefeitura.")
    elif "alagado" in texto or "enchente" in texto:
        msg.body("🌊 Recebido! Marque sua localização e aguarde a rota segura.")
    elif "ajuda" in texto or "preciso" in texto:
        msg.body("🆘 Pedido registrado. Tipo de ajuda: água, comida ou remédio?")
    elif "água" in texto or "agua" in texto:
        msg.body("💧 Pedido de água registrado. Um voluntário vai até você em breve.")
    elif "comida" in texto:
        msg.body("🍱 Pedido de comida registrado. Aguarde contato.")
    elif "remédio" in texto or "remedio" in texto:
        msg.body("💊 Pedido de remédio registrado. Informe o nome do remédio.")
    elif "chuva" in texto or "alerta" in texto:
        msg.body("⚠️ Alerta ativo na sua região. Prepare 2 dias de água e comida. Siga a rota segura.")
    else:
        msg.body(
            "🌊 *Rota Segura* — Prevenção e socorro em enchentes\n\n"
            "Digite:\n"
            "• *bueiro* — reportar risco\n"
            "• *alagado* — reportar enchente\n"
            "• *ajuda* — pedir socorro\n"
            "• *chuva* — ver alerta da região"
        )

    return str(resp)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
