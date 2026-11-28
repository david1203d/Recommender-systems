Laborator 05: Cosine Similarity (Sisteme de Recomandare)

DATASET
- tesco_sample.json: produse de la Tesco (266 de produse). Fiecare produs are un camp "description" cu text si tag-uri HTML.

CE FACE SCRIPTUL (cosine_similarity_tesco.py)
1. Citeste produsele din tesco_sample.json.
2. Curata descrierile: elimina tag-urile HTML, decodifica entitatile (&amp; etc.), trece totul cu litere mici si elimina cifrele si caracterele speciale.
3. Elimina produsele cu descriere prea scurta (sub 20 de cuvinte, de exemplu doar textul standard "Return to Tesco Stores Ltd...") si produsele duplicate. Din 266 de produse raman 170.
4. Transforma textele in vectori TF-IDF (TfidfVectorizer din scikit-learn, cu eliminarea cuvintelor uzuale din engleza si a cuvintelor care apar in peste 50% dintre produse).
5. Calculeaza matricea de similaritate cosinus 170 x 170 (cosine_similarity din scikit-learn) si o salveaza in similarity_matrix.csv.
6. Afiseaza cele mai asemanatoare 10 perechi de produse.

RULARE (in ordinea aceasta)
1. (Optional) Creeaza si activeaza un mediu virtual Python:
     python3 -m venv .venv
     source .venv/bin/activate
2. Instaleaza bibliotecile din requirements.txt (scikit-learn si pandas):
     pip install -r requirements.txt
3. Ruleaza scriptul, din folderul in care se afla tesco_sample.json:
     python cosine_similarity_tesco.py
4. Rezultat: in terminal apar numarul de produse folosite, dimensiunea matricei si cele mai asemanatoare 10 perechi, iar in folder se creeaza similarity_matrix.csv.

SURSA
Scriptul a fost adaptat dupa tutorialul "Document Similarity Using Cosine Similarity" (Sandani Fernando, Medium): TF-IDF + cosine_similarity din scikit-learn. Fata de tutorial, textele vin din campul "description" din fisierul JSON si au fost curatate de HTML.

REZULTATE (exemple de produse asemanatoare)
1. Bondi Sands Aero Self Tanning Foam 225Ml  <->  Bondi Sands 1 Hour Express Foam 225Ml
   Scor cosine similarity: 0.910
   Are sens: ambele sunt spume de bronzat pentru piele (self tanning foam) din aceeasi gama, iar descrierile folosesc aceleasi cuvinte (self tanning foam, coconut, aerosol foam, skin etc.).

2. 20 Copper Wire Lights  <->  Led Bottle Lights
   Scor cosine similarity: 0.980
   Are sens: ambele sunt lumini decorative cu LED-uri, care functioneaza cu baterii AA si sunt doar pentru interior. Scorul foarte mare vine si din textul de avertismente, comun celor doua produse.

Pentru comparatie, doua produse fara legatura au scor 0.000: Tesco 180Mm Combination Pliers si Tesco Universal Bulb Kit.