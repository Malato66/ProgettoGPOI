from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import authenticate, login


#from .forms import ModuloDatiForm
from .forms import RegistrazioneForm

from .forms import TestPoliticoForm
from .models import RisultatoTest
from .domande import DOMANDE
from .partiti import calcola_coordinate_partiti


def index(request):
    risultati = RisultatoTest.objects.all()
    
    punti = [
        {
            "x": float(r.asse_x),
            "y": float(r.asse_y)
        }
        for r in risultati
    ]
    
    return render(request, "index.html", {
        "punti_json": punti,
        "partiti_json": calcola_coordinate_partiti(),
        "totale_test": risultati.count()
    })

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)  # Crea la sessione per l'utente
            return redirect('index')
            
    return render(request, 'login.html')

def registrazione(request):
    if request.method == 'POST':
        form = RegistrazioneForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('index')  # Sostituisci 'index' con il name della tua home in urls.py
    else:
        form = RegistrazioneForm()
        
    return render(request, 'registrazione.html', {'form': form})


def risultato_view(request, pk):
    risultato = get_object_or_404(RisultatoTest, pk=pk)
    return render(request, "risultato.html", {"risultato": risultato})

@login_required
def test_view(request):
    if request.method == "POST":
        form = TestPoliticoForm(request.POST)
        if form.is_valid():
            dati = form.cleaned_data
            totale_x = 0.0
            totale_y = 0.0
            risposte_salvate = {}

            for d in DOMANDE:
                q_id = d["id"]
                valore_risposta = dati[q_id]  # Sarà un intero tra -2 e +2
                
                # Calcolo dei pesi
                totale_x += valore_risposta * d["peso_x"]
                totale_y += valore_risposta * d["peso_y"]
                
                # Salviamo la risposta grezza
                risposte_salvate[q_id] = valore_risposta

            # Salvataggio nel DB
            risultato = RisultatoTest.objects.create(
                utente=request.user,
                asse_x=round(totale_x, 2),
                asse_y=round(totale_y, 2),
                risposte_raw=risposte_salvate
            )
            return redirect("pagina_risultato", pk=risultato.pk)
    else:
        form = TestPoliticoForm()

    return render(request, "modulo.html", {"form": form})
