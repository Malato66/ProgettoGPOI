# ProgettoGPOI


• Realizzazione dell'ambiente virtuale: python -m venv .venv
• Attivazione dell'ambiente virtuale: .venv\Scripts\activate 
  (su Linux/macOS: source .venv/bin/activate)
• Installazione librerie per la gestione back-end: pip3 install django
• Creazione dell'app loginPage: python manage.py startapp loginPage
• Inizializzazione del database: python manage.py migrate
• Creazione dell'utente admin: python manage.py createsuperuser
• Configurazione dei file di sistema e delle rotte: urls.py, settings.py

• Creazione dei template personalizzati in templates/:
	• index.html, login.html, registrazione.html
	• modulo.html, conferma.html, risultato.html

• Progettazione del modello RisultatoTest (models.py) collegato agli utenti registrati, 
  con salvataggio delle coordinate cartesiane (asse_x, asse_y) e backup delle risposte grezze tramite JSONField

• Implementazione del questionario dinamico (domande.py + forms.py) 
  basato su un sistema di pesi sugli assi X (Economia) e Y (Diritti/Autorità) e stilizzazione CSS dei radio button

• Calcolo del posizionamento politico nella view e visualizzazione grafica dei 
  risultati su piano cartesiano a 4 quadranti tramite Chart.js (risultato.html)


Per ricreare il virtual environment:

• python -m venv .venv
• pip install -r requirements.txt