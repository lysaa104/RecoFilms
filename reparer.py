import pandas as pd

# 1. On charge ton fichier actuel
path = "data/movies.csv"
try:
    # On force la lecture malgré les erreurs précédentes pour pouvoir réparer
    original_df = pd.read_csv(path, on_bad_lines='skip') 
    print("Fichier original chargé.")
except Exception as e:
    print(f"Erreur lors du chargement : {e}")

# 2. On prépare les nouveaux films proprement
nouveaux_donnees = [
    {"title": "Avatar: The Way of Water", "genres": "Action Science Fiction", "release_date": "2022-12-16", "overview": "Jake Sully lives with his family on Pandora", "keywords": "space alien"},
    {"title": "Dune: Part Two", "genres": "Science Fiction Adventure", "release_date": "2024-03-01", "overview": "Paul Atreides unites with the Fremen", "keywords": "desert"},
    {"title": "Oppenheimer", "genres": "Drama History", "release_date": "2023-07-21", "overview": "The story of the atomic bomb", "keywords": "physics"},
    {"title": "Spider-Man: No Way Home", "genres": "Action Science Fiction", "release_date": "2021-12-17", "overview": "Multiverse battle", "keywords": "superhero"},
    {"title": "Inside Out 2", "genres": "Animation Family", "release_date": "2024-06-14", "overview": "New emotions in Riley head", "keywords": "emotions"},
    {"title": "Barbie", "genres": "Comedy", "release_date": "2023-07-21", "overview": "Barbie goes to the real world", "keywords": "doll"}
]

# 3. On crée le nouveau tableau et on fusionne
df_new = pd.DataFrame(nouveaux_donnees)
df_final = pd.concat([original_df, df_new], ignore_index=True)

# 4. On enregistre proprement
df_final.to_csv(path, index=False)
print("✅ Terminé ! Le fichier movies.csv est réparé avec les nouveaux films.")