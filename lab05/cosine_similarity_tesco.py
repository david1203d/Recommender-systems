import html
import json
import re

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Dataset: produse de la Tesco, fiecare cu un camp "description" (text + tag-uri HTML)
PATH_DATASET = 'tesco_sample.json'
PATH_MATRICE = 'similarity_matrix.csv'
TOP_PERECHI = 10
MIN_CUVINTE = 20  # descrierile mai scurte nu contin informatie utila


def clean_html(text):
    """Elimina tag-urile HTML, decodifica entitatile (&amp; etc.) si normalizeaza spatiile."""
    text = re.sub(r'<[^>]+>', ' ', text)   # scoate tag-urile
    text = html.unescape(text)             # &amp; -> &
    return re.sub(r'\s+', ' ', text).strip()


def preprocess(text):
    """Preprocesare: litere mici, fara cifre si caractere speciale."""
    text = text.lower()
    text = re.sub(r'[^a-z\s]', ' ', text)  # pastreaza doar literele
    return re.sub(r'\s+', ' ', text).strip()


def main():
    # 1. Citim produsele
    with open(PATH_DATASET, encoding='utf-8') as f:
        produse = json.load(f)
    print(f"Produse incarcate: {len(produse)}")

    # Pregatirea textelor: HTML -> text curat -> litere mici, fara cifre/caractere speciale
    nume, texte, vazute = [], [], set()
    for p in produse:
        text = preprocess(clean_html(p['description']))
        # Sarim peste produsele fara descriere utila (prea scurta) si peste cele duplicate
        if len(text.split()) < MIN_CUVINTE or text in vazute or p['name'] in nume:
            continue
        vazute.add(text)
        nume.append(p['name'])
        texte.append(text)
    print(f"Produse folosite dupa curatare: {len(nume)}")

    # 2. TF-IDF (cu eliminarea stopwords din limba engleza)
    tfidf = TfidfVectorizer(stop_words='english', max_df=0.5)  # max_df: ignora cuvintele din peste 50% dintre produse
    matrice_tfidf = tfidf.fit_transform(texte)
    print(f"Dimensiunea vocabularului: {len(tfidf.vocabulary_)}")

    # 3. Matricea de similaritate cosinus (produs x produs)
    sim = cosine_similarity(matrice_tfidf)
    print(f"Matricea de similaritate: {sim.shape}")
    pd.DataFrame(sim, index=nume, columns=nume).to_csv(PATH_MATRICE, encoding='utf-8')
    print(f"Matricea a fost salvata in {PATH_MATRICE}")

    # 4. Cele mai asemanatoare perechi (fara produsul cu el insusi)
    perechi = []
    for i in range(len(nume)):
        for j in range(i + 1, len(nume)):
            perechi.append((sim[i][j], nume[i], nume[j]))
    perechi.sort(reverse=True)

    print(f"\nCele mai asemanatoare {TOP_PERECHI} perechi de produse:")
    for scor, a, b in perechi[:TOP_PERECHI]:
        print(f"  {scor:.3f}  |  {a}  <->  {b}")


if __name__ == '__main__':
    main()
