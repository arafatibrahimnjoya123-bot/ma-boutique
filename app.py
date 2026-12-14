from flask import Flask, request, jsonify, render_template
import json
import os

app = Flask(__name__)

if os.path.exists("commandes.json"):
    with open("commandes.json", "r") as f:
        commandes = json.load(f)
else:
    commandes = []

def sauvegarder():
    with open("commandes.json", "w") as f:
        json.dump(commandes, f)

@app.route('/', methods=['GET'])
def accueil():
    return render_template("index.html")

@app.route('/commande', methods=['POST'])
def recevoir():
    data = request.get_json()
    nouvelle = {
        "id": len(commandes) + 1,
        "client": data.get("client", "Client"),
        "produit": data.get("produit"),
        "total": data.get("total"),
        "statut": "En préparation"
    }
    commandes.append(nouvelle)
    sauvegarder()
    return jsonify({"message": "Commande bien reçue !", "commande": nouvelle})

@app.route('/commandes', methods=['GET'])
def voir():
    return jsonify(commandes)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
