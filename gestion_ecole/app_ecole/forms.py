from django import forms
from .models import Classe, Etudiant, Inscription

class ClasseForm(forms.ModelForm):
    class Meta:
        model = Classe
        fields = ['nom', 'niveau']
        widgets = {
            'nom': forms.TextInput(attrs={'required': True}),
            'niveau': forms.TextInput(attrs={'required': True}),
        }

class EtudiantForm(forms.ModelForm):
    class Meta:
        model = Etudiant
        fields = ['nom', 'prenom', 'date_naissance', 'telephone', 'email']
        widgets = {
            'date_naissance': forms.DateInput(attrs={'type': 'date'}),
            'telephone': forms.NumberInput(),
            'email': forms.EmailInput(),
        }

class InscriptionForm(forms.ModelForm):
    class Meta:
        model = Inscription
        fields = ['etudiant', 'classe', 'date_inscription']
        widgets = {
            'date_inscription': forms.DateInput(attrs={'type': 'date'}),
        }
