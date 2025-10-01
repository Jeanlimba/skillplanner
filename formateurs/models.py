# formateurs/models.py
from django.db import models

class Formateur(models.Model):
    TYPE_FORMATEUR = [
        ('I', 'Interne'),
        ('E', 'Externe'),
    ]
    
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    email = models.EmailField()
    telephone = models.CharField(max_length=20)
    type_formateur = models.CharField(max_length=1, choices=TYPE_FORMATEUR)
    organisme = models.CharField(max_length=100, blank=True)
    tarif_horaire = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    competences = models.ManyToManyField('employes.Competence')
    disponibilites = models.TextField(blank=True)
    actif = models.BooleanField(default=True)
    
    def __str__(self):
        return f"{self.prenom} {self.nom} ({self.get_type_formateur_display()})"
    
    @property
    def nom_complet(self):
        return f"{self.prenom} {self.nom}"