from flask import Flask, request, jsonify, render_template
import pandas as pd

app = Flask(__name__)

# Chargement de la base de données
# Assure-toi que le fichier est bien dans le dossier data/
try:
    movies = pd.read_csv("data/movies.csv")
except FileNotFoundError:
    print("Erreur : Le fichier data/movies.csv est introuvable !")

# Nettoyage de base
movies["genres"] = movies["genres"].fillna("").astype(str)
movies["overview"] = movies["overview"].fillna("").astype(str)
movies["keywords"] = movies["keywords"].fillna("").astype(str)
movies["release_date"] = movies["release_date"].fillna("").astype(str)
movies["title"] = movies["title"].fillna("Inconnu").astype(str)

@app.route("/")
def home():
    return render_template("questionnaire.html")

@app.route("/recommend", methods=["POST"])
def recommend():
    data = request.get_json()

    genre_pref = data.get("genre", "")
    films_pref = data.get("films", [])
    actors_pref = data.get("actors", [])
    year_range = data.get("yearRange", "")

    results = movies.copy()
    
    # On crée une colonne 'score' pour classer les films par pertinence
    results['score'] = 0

    # 1. Bonus Genre (+3 points)
    if genre_pref:
        mask = results["genres"].str.lower().str.contains(genre_pref.lower(), na=False)
        results.loc[mask, 'score'] += 3

    # 2. Bonus Année (+2 points)
    if year_range and "-" in year_range:
        try:
            start, end = year_range.split("-")
            # Extraction de l'année et comparaison
            mask = (results["release_date"].str[:4].replace('', '0').astype(float) >= float(start)) & \
                   (results["release_date"].str[:4].replace('', '0').astype(float) <= float(end))
            results.loc[mask, 'score'] += 2
        except:
            pass

    # 3. Bonus Mots-clés (Films + Acteurs) (+5 points par correspondance)
    # On cherche chaque mot individuellement pour être plus souple
    search_terms = [t.lower() for t in (films_pref + actors_pref) if t.strip()]
    for term in search_terms:
        mask = results["overview"].str.lower().str.contains(term, na=False) | \
               results["keywords"].str.lower().str.contains(term, na=False)
        results.loc[mask, 'score'] += 5

    # --- FINALISATION ---
    # On trie par score : les films qui correspondent le mieux sont en haut
    final_results = results[results['score'] > 0].sort_values(by='score', ascending=False)

    if not final_results.empty:
        # On prend les 10 meilleurs résultats
        recommendations = final_results.head(10)["title"].tolist()
    else:
        # Si rien ne correspond aux critères, on donne un petit échantillon au hasard
        # pour éviter que l'utilisateur pense que ça ne marche pas
        recommendations = movies.sample(min(5, len(movies)))["title"].tolist()

    return jsonify({"recommendations": recommendations})

if __name__ == "__main__":
    app.run(debug=True)