"""
Formulaires pour EduSoutien
"""

from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Profil, Classe, Cours, Devoir, Soumission


# Formulaire d'inscription
class FormulaireInscription(UserCreationForm):
    ROLE_CHOICES = [
        ('eleve', 'Élève'),
        ('enseignant', 'Enseignant'),
    ]
    prenom = forms.CharField(max_length=50, label="Prénom")
    nom = forms.CharField(max_length=50, label="Nom")
    email = forms.EmailField(label="Email")
    role = forms.ChoiceField(choices=ROLE_CHOICES, label="Je suis")

    class Meta:
        model = User
        fields = ['username', 'prenom', 'nom', 'email', 'password1', 'password2']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.first_name = self.cleaned_data['prenom']
        user.last_name = self.cleaned_data['nom']
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
            # Créer le profil automatiquement
            Profil.objects.create(
                utilisateur=user,
                role=self.cleaned_data['role']
            )
        return user


# Formulaire de connexion
class FormulaireConnexion(forms.Form):
    username = forms.CharField(label="Nom d'utilisateur")
    password = forms.CharField(widget=forms.PasswordInput, label="Mot de passe")


# Formulaire de création de classe
class FormulaireClasse(forms.ModelForm):
    class Meta:
        model = Classe
        fields = ['nom', 'matiere', 'description']
        labels = {
            'nom': 'Nom de la classe',
            'matiere': 'Matière',
            'description': 'Description (facultatif)',
        }


# Formulaire pour rejoindre une classe
class FormulaireRejoindreClasse(forms.Form):
    code_acces = forms.CharField(
        max_length=10,
        label="Code d'accès",
        widget=forms.TextInput(attrs={'placeholder': 'Ex: ABC123'})
    )


# Formulaire de publication de cours
class FormulaireCours(forms.ModelForm):
    class Meta:
        model = Cours
        fields = ['titre', 'contenu', 'fichier']
        labels = {
            'titre': 'Titre du cours',
            'contenu': 'Contenu',
            'fichier': 'Fichier (facultatif)',
        }


# Formulaire de création de devoir
class FormulaireDevoir(forms.ModelForm):
    class Meta:
        model = Devoir
        fields = ['titre', 'description','fichier', 'date_limite']
        labels = {
            'titre': 'Titre du devoir',
            'description': 'Instructions',
            'fichier': '📎 Fichier du devoir (facultatif)',
            'date_limite': 'Date limite',
        }
        widgets = {
            'date_limite': forms.DateInput(attrs={'type': 'date'}),
        }


# Formulaire de soumission de devoir
class FormulaireSoumission(forms.ModelForm):
    class Meta:
        model = Soumission
        fields = ['contenu']
        labels = {
            'contenu': 'Votre réponse',
        }


# Formulaire de correction (note + commentaire)
class FormulaireCorrection(forms.ModelForm):
    class Meta:
        model = Soumission
        fields = ['note', 'commentaire']
        labels = {
            'note': 'Note (sur 20)',
            'commentaire': 'Commentaire',
        }
        widgets = {
            'note': forms.NumberInput(attrs={'min': 0, 'max': 20, 'step': 0.5}),
        }
