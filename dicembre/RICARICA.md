# Come escono i post

- **Buffer (Instagram, LinkedIn, TikTok):** l'attività programmata «Rabbocco coda Buffer» gira ogni sera alle 20:54 e riempie i posti liberi (massimo 10) con le voci future di `ottobre/coda_buffer.json`, in ordine di data, saltando quelle già in coda. `novembre/src/manifest.py` e `dicembre/src/manifest.py` aggiornano quel file: dopo aver modificato testi o grafiche, rilanciarli e fare push.
- Canale TikTok attuale: 6adf14242f1f5ed648d660dd (il vecchio 679ca1a0… non esiste più).
- **Typefully (X, Threads, Bluesky, Note Substack):** i lapidari di dicembre (`lapidari_da_riciclare` in `coda_dicembre.json`) sono già programmati alle 12:00 dal 4 al 23 dicembre: 9 dei 10 post gratuiti del mese.
- **Metricool:** Shorts di YouTube; Threads e Bluesky in più quando Riccardo li collega al brand.

## 12/12/2026 — calendario dell'avvento
Dal 14 al 24 dicembre ogni giorno feriale esce una casella (animazione) su tutti i canali, al posto del contenuto del giorno.
Spostati in `ottobre/coda_buffer.json`: Istat under 16 → 4/1/2027, «sperate di diventare milionari» → 7/1, Monopoly/storia della patrimoniale → 8/1, 80% Irpef → 12/1.
Babbo Natale (23/12) tolto dalla coda e messo in `dicembre/sospesi_babbo_natale.json`. Se si rilancia `dicembre/src/manifest.py`, riapplicare queste date.

## 12/12/2026 sera — limite Buffer (10 post programmati per canale, piano gratuito)
Per lasciare posto alle caselle del 21–24/12, le voci da gennaio in poi sono state tolte da `ottobre/coda_buffer.json` e messe in `dicembre/sospesi_gennaio.json`: dopo il 24/12 vanno rimesse nel file, così il rabbocco serale le riprende.
Messe in bozza su Buffer (da riprogrammare dopo il 24/12): quiz «chi l'ha detto 2» (28/12), Shafir (29/12), Palazzo Chigi (30/12), Thiel (31/12), su Instagram, LinkedIn e TikTok.
