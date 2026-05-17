"""
Modèles de base de données pour EduSoutien
Chaque classe = une table dans MySQL
"""

from django.db import models
from django.contrib.auth.models import User


# Table CLASSE
class Classe(models.Model):
    nom = models.CharField(max_length=100)
    matiere = models.CharField(max_length=100)
    code_acces = models.CharField(max_length=10, unique=True)
    description = models.TextField(blank=True)
    enseignant = models.ForeignKey(User, on_delete=models.CASCADE, related_name='classes_creees')
    date_creation = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nom} - {self.matiere}"

    class Meta:
        verbose_name = "Classe"
        verbose_name_plural = "Classes"


# Table INSCRIPTION (un élève rejoint une classe)
class Inscription(models.Model):
    eleve = models.ForeignKey(User, on_delete=models.CASCADE, related_name='inscriptions')
    classe = models.ForeignKey(Classe, on_delete=models.CASCADE, related_name='inscriptions')
    date_inscription = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.eleve.username} → {self.classe.nom}"

    class Meta:
        unique_together = ('eleve', 'classe')  # Un élève ne peut pas s'inscrire 2 fois


# Table COURS
class Cours(models.Model):
    titre = models.CharField(max_length=200)
    contenu = models.TextField()
    fichier = models.FileField(upload_to='cours/', blank=True, null=True)
    classe = models.ForeignKey(Classe, on_delete=models.CASCADE, related_name='cours')
    date_publication = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titre


# Table DEVOIR
class Devoir(models.Model):
    titre = models.CharField(max_length=200)
    description = models.TextField()
    fichier = models.FileField(upload_to='devoirs/', blank=True, null=True)  # Fichier du devoir
    date_limite = models.DateField()
    classe = models.ForeignKey(Classe, on_delete=models.CASCADE, related_name='devoirs')
    date_creation = models.DateTimeField(auto_now_add=True)

    # Grille d'évaluation manuelle (texte JSON stocké)
    grille_json = models.TextField(blank=True, default='')

    def __str__(self):
        return self.titre

    def total_points_grille(self):
        """Calcule le total des points de la grille"""
        import json
        if not self.grille_json:
            return 0
        try:
            criteres = json.loads(self.grille_json)
            return sum(c.get('points', 0) for c in criteres)
        except:
            return 0


# Table CRITERE DE GRILLE (chaque ligne de la grille d'évaluation)
class CritereGrille(models.Model):
    devoir = models.ForeignKey(Devoir, on_delete=models.CASCADE, related_name='criteres')
    titre = models.CharField(max_length=200)       # Ex: "Introduction"
    description = models.TextField(blank=True)      # Ex: "L'élève présente clairement..."
    points_max = models.FloatField(default=4.0)     # Points max pour ce critère

    def __str__(self):
        return f"{self.titre} ({self.points_max} pts)"


# Table SOUMISSION (un élève envoie un devoir)
class Soumission(models.Model):
    eleve = models.ForeignKey(User, on_delete=models.CASCADE, related_name='soumissions')
    devoir = models.ForeignKey(Devoir, on_delete=models.CASCADE, related_name='soumissions')
    contenu = models.TextField(blank=True)                          # Réponse texte
    fichier = models.FileField(upload_to='soumissions/', blank=True, null=True)  # Fichier soumis
    note = models.FloatField(null=True, blank=True)                 # Note finale
    commentaire = models.TextField(blank=True)
    date_soumission = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.eleve.username} → {self.devoir.titre}"


# Table NOTE PAR CRITERE (note donnée pour chaque critère de la grille)
class NoteCritere(models.Model):
    soumission = models.ForeignKey(Soumission, on_delete=models.CASCADE, related_name='notes_criteres')
    critere = models.ForeignKey(CritereGrille, on_delete=models.CASCADE)
    points_obtenus = models.FloatField(default=0)
    commentaire = models.TextField(blank=True)

    def __str__(self):
        return f"{self.soumission.eleve.username} - {self.critere.titre}: {self.points_obtenus}"


# Table PROFIL (info supplémentaire sur l'utilisateur)
class Profil(models.Model):
    ROLE_CHOICES = [
        ('eleve', 'Élève'),
        ('enseignant', 'Enseignant'),
    ]
    utilisateur = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profil')
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='eleve')
    telephone = models.CharField(max_length=20, blank=True)
    photo = models.ImageField(upload_to='photos/', blank=True, null=True)

    def __str__(self):
        return f"{self.utilisateur.username} ({self.role})"

    def est_enseignant(self):
        return self.role == 'enseignant'

    def est_eleve(self):
        return self.role == 'eleve'
