from django import forms
from .models import RisultatoTest
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .domande import DOMANDE

""" class ModuloDatiForm(forms.ModelForm):
    class Meta:
        model = RispostaForm
        fields = ['nome_progetto', 'descrizione'] """

SCELTE_RISPOSTA = [
    (-2, "Fortemente in disaccordo"),
    (-1, "In disaccordo"),
    (0, "Neutrale"),
    (1, "D'accordo"),
    (2, "Fortemente d'accordo"),
]

class TestPoliticoForm(forms.Form):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Crea un campo radio per ogni domanda nel dizionario
        for d in DOMANDE:
            self.fields[d["id"]] = forms.TypedChoiceField(
                label=d["testo"],
                choices=SCELTE_RISPOSTA,
                coerce=int,  # Converte automaticamente la stringa del form in numero intero
                widget=forms.RadioSelect(attrs={'class': 'lista-opzioni'})
            )

class RegistrazioneForm(UserCreationForm):
    email = forms.EmailField(required=True, label="Email")
    first_name = forms.CharField(max_length=30, required=True, label="Nome")
    last_name = forms.CharField(max_length=30, required=True, label="Cognome")

    class Meta:
        model = User
        fields = ('username', 'first_name', 'last_name', 'email', 'password1', 'password2')