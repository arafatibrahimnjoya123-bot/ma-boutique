from flask import Flask, render_template, request, jsonify
import requests
import os

app = Flask(__name__)

GOOGLE_URL = "https://script.google.com/macros/s/AKfycby2ZEmOkBDH0oiRQRYp8dy_cQ5ed-t0oB63rRH2uSHtYq7Z-ZHpHdYEGmxGQDqp2sXn/exec"

@app.route("/")
def accueil():
    return render_template("index.html")

@app.route("/commande", methods=["POST"])
def ajouter_commande():
    data = request.get_json()
    # 1. On envoie à Google Sheets, ça ne s'efface plus
    try:
        requests.post(GOOGLE_URL, json=data, timeout=10)
    except:
        pass
    return jsonify({"message": "Commande ajoutée"})

@app.route("/commandes", methods=["GET"])
def liste_commandes():
    # 2. On lit depuis Google Sheets, pas depuis la mémoire
    try:
        r = requests.get(GOOGLE_URL, timeout=10)
        return jsonify(r.json())
    except:
        return jsonify([])

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
