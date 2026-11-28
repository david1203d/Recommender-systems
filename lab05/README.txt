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

RULARE
pip install scikit-learn pandas
python cosine_similarity_tesco.py

REZULTATE (exemple de produse asemanatoare)
1. Bondi Sands Aero Self Tanning Foam 225Ml  <->  Bondi Sands 1 Hour Express Foam 225Ml
   Scor cosine similarity: 0.910
   Are sens: ambele sunt spume de bronzat pentru piele (self tanning foam) din aceeasi gama, iar descrierile folosesc aceleasi cuvinte (self tanning foam, coconut, aerosol foam, skin etc.).

2. 20 Copper Wire Lights  <->  Led Bottle Lights
   Scor cosine similarity: 0.980
   Are sens: ambele sunt lumini decorative cu LED-uri, care functioneaza cu baterii AA si sunt doar pentru interior. Scorul foarte mare vine si din textul de avertismente, comun celor doua produse.

Pentru comparatie, doua produse fara legatura au scor 0.000: Tesco 180Mm Combination Pliers si Tesco Universal Bulb Kit.
