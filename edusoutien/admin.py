from django.contrib import admin
from .models import Profil, Classe, Inscription, Cours, Devoir, Soumission, CritereGrille, NoteCritere

admin.site.register(Profil)
admin.site.register(Classe)
admin.site.register(Inscription)
admin.site.register(Cours)
admin.site.register(Devoir)
admin.site.register(Soumission)
admin.site.register(CritereGrille)
admin.site.register(NoteCritere)

admin.site.site_header = "Administration EduSoutien"
admin.site.site_title = "EduSoutien Admin"
