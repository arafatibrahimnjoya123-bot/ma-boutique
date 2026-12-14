document.getElementById('btn').addEventListener('click', async () => {
  const nom = document.getElementById('nom').value;
  const produitTexte = document.getElementById('produit').value;
  const parties = produitTexte.split(' - ');
  const produit = parties[0];
  const total = parseInt(parties[1]);

  const res = await fetch('/commande', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({client: nom, produit: produit, total: total})
  });
  const data = await res.json();
  document.getElementById('resultat').innerText = data.message;
  charger();
});

async function charger() {
  const res = await fetch('/commandes');
  const liste = await res.json();
  document.getElementById('liste').innerHTML = liste.map(c => `<p>${c.id} - ${c.client} : ${c.produit} - ${c.total} FCFA - ${c.statut}</p>`).join('');
}
charger();
