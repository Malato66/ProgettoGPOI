from django.db import models
from django.contrib.auth.models import User

class RisultatoTest(models.Model):
    utente = models.ForeignKey(User, on_delete=models.CASCADE) # collega il risultato a chi ha fatto login
    
    asse_x = models.FloatField()
    asse_y = models.FloatField()

    risposte_raw = models.JSONField(default=dict)
    data_invio = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.utente} - {self.asse_x} - {self.asse_y} - {self.data_invio}"