from flask import Flask, render_template, request, jsonify
import json
import os

app = Flask(__name__)

# Charger les commandes si le fichier existe
try:
    with open("commandes.json", "r") as f:
        commandes = json.load(f)
except:
    commandes = []

def sauvegarder():
    try:
        with open("commandes.json", "w") as f:
            json.dump(commandes, f)
    except:
        pass

@app.route("/")
def accueil():
    return render_template("index.html")

@app.route("/commande", methods=["POST"])
def ajouter_commande():
    data = request.get_json()
    commandes.append(data)
    sauvegarder()
    return jsonify({"message": "Commande ajoutée"})

@app.route("/commandes", methods=["GET"])
def liste_commandes():
    return jsonify(commandes)

import os
if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
