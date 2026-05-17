"""
Vues (logique) pour EduSoutien
Chaque fonction = une page du site
"""

import random
import string
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Profil, Classe, Inscription, Cours, Devoir, Soumission, CritereGrille, NoteCritere
from .forms import (
    FormulaireInscription, FormulaireConnexion, FormulaireClasse,
    FormulaireRejoindreClasse, FormulaireCours, FormulaireDevoir,
    FormulaireSoumission, FormulaireCorrection
)


# ==================== PAGES PUBLIQUES ====================

def page_accueil(request):
    """Page d'accueil du site"""
    return render(request, 'edusoutien/accueil.html')


def page_inscription(request):
    """Inscription d'un nouvel utilisateur"""
    if request.user.is_authenticated:
        return redirect('tableau_de_bord')

    if request.method == 'POST':
        formulaire = FormulaireInscription(request.POST)
        if formulaire.is_valid():
            user = formulaire.save()
            login(request, user)
            messages.success(request, f"Bienvenue {user.first_name} ! Votre compte a été créé.")
            return redirect('tableau_de_bord')
        else:
            messages.error(request, "Erreur dans le formulaire. Vérifiez les champs.")
    else:
        formulaire = FormulaireInscription()

    return render(request, 'edusoutien/inscription.html', {'formulaire': formulaire})


def page_connexion(request):
    """Connexion d'un utilisateur existant"""
    if request.user.is_authenticated:
        return redirect('tableau_de_bord')

    if request.method == 'POST':
        formulaire = FormulaireConnexion(request.POST)
        if formulaire.is_valid():
            username = formulaire.cleaned_data['username']
            password = formulaire.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f"Bonjour {user.first_name} !")
                return redirect('tableau_de_bord')
            else:
                messages.error(request, "Nom d'utilisateur ou mot de passe incorrect.")
    else:
        formulaire = FormulaireConnexion()

    return render(request, 'edusoutien/connexion.html', {'formulaire': formulaire})


def page_deconnexion(request):
    """Déconnexion"""
    logout(request)
    messages.info(request, "Vous êtes déconnecté.")
    return redirect('accueil')


# ==================== TABLEAU DE BORD ====================

@login_required
def tableau_de_bord(request):
    """Tableau de bord principal selon le rôle"""
    profil = get_object_or_404(Profil, utilisateur=request.user)

    if profil.est_enseignant():
        # Classes créées par l'enseignant
        mes_classes = Classe.objects.filter(enseignant=request.user)
        contexte = {
            'profil': profil,
            'mes_classes': mes_classes,
        }
        return render(request, 'edusoutien/dashboard_enseignant.html', contexte)
    else:
        # Classes où l'élève est inscrit
        mes_inscriptions = Inscription.objects.filter(eleve=request.user)
        mes_classes = [i.classe for i in mes_inscriptions]
        contexte = {
            'profil': profil,
            'mes_classes': mes_classes,
        }
        return render(request, 'edusoutien/dashboard_eleve.html', contexte)


# ==================== GESTION DES CLASSES ====================

@login_required
def creer_classe(request):
    """Créer une nouvelle classe (enseignant seulement)"""
    profil = get_object_or_404(Profil, utilisateur=request.user)
    if not profil.est_enseignant():
        messages.error(request, "Seuls les enseignants peuvent créer des classes.")
        return redirect('tableau_de_bord')

    if request.method == 'POST':
        formulaire = FormulaireClasse(request.POST)
        if formulaire.is_valid():
            classe = formulaire.save(commit=False)
            classe.enseignant = request.user
            # Générer un code d'accès aléatoire
            code = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
            while Classe.objects.filter(code_acces=code).exists():
                code = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
            classe.code_acces = code
            classe.save()
            messages.success(request, f"Classe créée ! Code d'accès : {code}")
            return redirect('detail_classe', pk=classe.pk)
    else:
        formulaire = FormulaireClasse()

    return render(request, 'edusoutien/creer_classe.html', {'formulaire': formulaire})


@login_required
def rejoindre_classe(request):
    """Rejoindre une classe avec un code (élève seulement)"""
    profil = get_object_or_404(Profil, utilisateur=request.user)
    if not profil.est_eleve():
        messages.error(request, "Seuls les élèves peuvent rejoindre des classes.")
        return redirect('tableau_de_bord')

    if request.method == 'POST':
        formulaire = FormulaireRejoindreClasse(request.POST)
        if formulaire.is_valid():
            code = formulaire.cleaned_data['code_acces'].upper()
            try:
                classe = Classe.objects.get(code_acces=code)
                # Vérifier si déjà inscrit
                if Inscription.objects.filter(eleve=request.user, classe=classe).exists():
                    messages.warning(request, "Vous êtes déjà inscrit dans cette classe.")
                else:
                    Inscription.objects.create(eleve=request.user, classe=classe)
                    messages.success(request, f"Vous avez rejoint la classe : {classe.nom}")
                return redirect('detail_classe', pk=classe.pk)
            except Classe.DoesNotExist:
                messages.error(request, "Code d'accès invalide. Vérifiez et réessayez.")
    else:
        formulaire = FormulaireRejoindreClasse()

    return render(request, 'edusoutien/rejoindre_classe.html', {'formulaire': formulaire})


@login_required
def detail_classe(request, pk):
    """Détails d'une classe : cours, devoirs, élèves"""
    classe = get_object_or_404(Classe, pk=pk)
    profil = get_object_or_404(Profil, utilisateur=request.user)

    # Vérifier l'accès
    est_enseignant = profil.est_enseignant() and classe.enseignant == request.user
    est_inscrit = Inscription.objects.filter(eleve=request.user, classe=classe).exists()

    if not est_enseignant and not est_inscrit:
        messages.error(request, "Vous n'avez pas accès à cette classe.")
        return redirect('tableau_de_bord')

    cours_liste = Cours.objects.filter(classe=classe).order_by('-date_publication')
    devoirs_liste = Devoir.objects.filter(classe=classe).order_by('-date_creation')
    eleves_inscrits = Inscription.objects.filter(classe=classe)

    contexte = {
        'classe': classe,
        'profil': profil,
        'est_enseignant': est_enseignant,
        'cours_liste': cours_liste,
        'devoirs_liste': devoirs_liste,
        'eleves_inscrits': eleves_inscrits,
    }
    return render(request, 'edusoutien/detail_classe.html', contexte)


# ==================== GESTION DES COURS ====================

@login_required
def publier_cours(request, classe_pk):
    """Publier un cours dans une classe"""
    classe = get_object_or_404(Classe, pk=classe_pk)
    profil = get_object_or_404(Profil, utilisateur=request.user)

    if not (profil.est_enseignant() and classe.enseignant == request.user):
        messages.error(request, "Seul l'enseignant de cette classe peut publier des cours.")
        return redirect('detail_classe', pk=classe_pk)

    if request.method == 'POST':
        formulaire = FormulaireCours(request.POST, request.FILES)
        if formulaire.is_valid():
            cours = formulaire.save(commit=False)
            cours.classe = classe
            cours.save()
            messages.success(request, "Cours publié avec succès !")
            return redirect('detail_classe', pk=classe_pk)
    else:
        formulaire = FormulaireCours()

    return render(request, 'edusoutien/publier_cours.html', {
        'formulaire': formulaire,
        'classe': classe
    })


# ==================== GESTION DES DEVOIRS ====================

@login_required
def creer_devoir(request, classe_pk):
    """Créer un devoir avec fichier + grille d'évaluation"""
    classe = get_object_or_404(Classe, pk=classe_pk)
    profil = get_object_or_404(Profil, utilisateur=request.user)

    if not (profil.est_enseignant() and classe.enseignant == request.user):
        messages.error(request, "Accès refusé.")
        return redirect('detail_classe', pk=classe_pk)

    if request.method == 'POST':
        formulaire = FormulaireDevoir(request.POST, request.FILES)
        if formulaire.is_valid():
            devoir = formulaire.save(commit=False)
            devoir.classe = classe
            devoir.save()

            # Récupérer les critères de la grille envoyés depuis le formulaire
            titres = request.POST.getlist('critere_titre[]')
            descriptions = request.POST.getlist('critere_description[]')
            points = request.POST.getlist('critere_points[]')

            for i in range(len(titres)):
                if titres[i].strip():  # Ignorer les lignes vides
                    CritereGrille.objects.create(
                        devoir=devoir,
                        titre=titres[i],
                        description=descriptions[i] if i < len(descriptions) else '',
                        points_max=float(points[i]) if i < len(points) and points[i] else 4.0
                    )

            messages.success(request, "Devoir créé avec grille d'évaluation !")
            return redirect('detail_classe', pk=classe_pk)
    else:
        formulaire = FormulaireDevoir()

    return render(request, 'edusoutien/creer_devoir.html', {
        'formulaire': formulaire,
        'classe': classe
    })


@login_required
def generer_grille(request, devoir_pk):
    """Générer automatiquement une grille avec l'IA (Claude API)"""
    import json
    import urllib.request
    import urllib.error

    devoir = get_object_or_404(Devoir, pk=devoir_pk)
    profil = get_object_or_404(Profil, utilisateur=request.user)

    if not profil.est_enseignant():
        messages.error(request, "Accès refusé.")
        return redirect('tableau_de_bord')

    # Construire le prompt pour l'IA
    prompt = f"""Tu es un enseignant expert. Crée une grille d'évaluation pour ce devoir scolaire.

Titre du devoir : {devoir.titre}
Description : {devoir.description}

Génère exactement 5 critères d'évaluation adaptés à ce devoir.
Réponds UNIQUEMENT avec un JSON valide dans ce format exact, sans texte avant ou après :
[
  {{"titre": "Critère 1", "description": "Description du critère", "points_max": 4}},
  {{"titre": "Critère 2", "description": "Description du critère", "points_max": 4}},
  {{"titre": "Critère 3", "description": "Description du critère", "points_max": 4}},
  {{"titre": "Critère 4", "description": "Description du critère", "points_max": 4}},
  {{"titre": "Critère 5", "description": "Description du critère", "points_max": 4}}
]
Le total doit faire 20 points."""

    criteres_generes = []
    erreur_ia = None

    try:
        # Appel à l'API Claude
        data = json.dumps({
            "model": "claude-sonnet-4-20250514",
            "max_tokens": 800,
            "messages": [{"role": "user", "content": prompt}]
        }).encode('utf-8')

        req = urllib.request.Request(
            'https://api.anthropic.com/v1/messages',
            data=data,
            headers={
                'Content-Type': 'application/json',
                'anthropic-version': '2023-06-01',
                'x-api-key': 'VOTRE_CLE_API_ICI'  # Remplacer par votre clé
            }
        )

        with urllib.request.urlopen(req, timeout=15) as response:
            resultat = json.loads(response.read().decode('utf-8'))
            texte = resultat['content'][0]['text'].strip()
            criteres_generes = json.loads(texte)

    except Exception as e:
        # Si l'IA échoue, on génère une grille par défaut selon la matière
        erreur_ia = str(e)
        criteres_generes = generer_grille_defaut(devoir)

    return render(request, 'edusoutien/apercu_grille.html', {
        'devoir': devoir,
        'criteres': criteres_generes,
        'erreur_ia': erreur_ia,
    })


def generer_grille_defaut(devoir):
    """Grille générique si l'IA n'est pas disponible"""
    return [
        {"titre": "Compréhension du sujet", "description": "L'élève a bien compris ce qui était demandé.", "points_max": 4},
        {"titre": "Contenu et exactitude", "description": "Les informations données sont correctes et complètes.", "points_max": 6},
        {"titre": "Organisation et structure", "description": "Le travail est bien organisé et structuré.", "points_max": 4},
        {"titre": "Expression et clarté", "description": "L'élève s'exprime clairement et correctement.", "points_max": 3},
        {"titre": "Originalité et effort", "description": "L'élève a fait preuve d'effort et d'originalité.", "points_max": 3},
    ]


@login_required
def sauvegarder_grille(request, devoir_pk):
    """Sauvegarder la grille générée dans la base de données"""
    import json
    devoir = get_object_or_404(Devoir, pk=devoir_pk)
    profil = get_object_or_404(Profil, utilisateur=request.user)

    if not profil.est_enseignant():
        messages.error(request, "Accès refusé.")
        return redirect('tableau_de_bord')

    if request.method == 'POST':
        # Supprimer les anciens critères
        devoir.criteres.all().delete()

        titres = request.POST.getlist('critere_titre[]')
        descriptions = request.POST.getlist('critere_description[]')
        points = request.POST.getlist('critere_points[]')

        for i in range(len(titres)):
            if titres[i].strip():
                CritereGrille.objects.create(
                    devoir=devoir,
                    titre=titres[i],
                    description=descriptions[i] if i < len(descriptions) else '',
                    points_max=float(points[i]) if i < len(points) and points[i] else 4.0
                )

        messages.success(request, "Grille d'évaluation sauvegardée !")
        return redirect('detail_classe', pk=devoir.classe.pk)

    return redirect('detail_classe', pk=devoir.classe.pk)


@login_required
def soumettre_devoir(request, devoir_pk):
    """Soumettre un devoir (élève) - texte ou fichier"""
    devoir = get_object_or_404(Devoir, pk=devoir_pk)
    profil = get_object_or_404(Profil, utilisateur=request.user)

    if not profil.est_eleve():
        messages.error(request, "Seuls les élèves peuvent soumettre des devoirs.")
        return redirect('tableau_de_bord')

    deja_soumis = Soumission.objects.filter(eleve=request.user, devoir=devoir).exists()
    if deja_soumis:
        messages.warning(request, "Vous avez déjà soumis ce devoir.")
        return redirect('detail_classe', pk=devoir.classe.pk)

    if request.method == 'POST':
        contenu = request.POST.get('contenu', '').strip()
        fichier = request.FILES.get('fichier')

        if not contenu and not fichier:
            messages.error(request, "Ajoutez un texte ou un fichier.")
        else:
            soumission = Soumission.objects.create(
                eleve=request.user,
                devoir=devoir,
                contenu=contenu,
                fichier=fichier
            )
            messages.success(request, "Devoir soumis avec succès !")
            return redirect('detail_classe', pk=devoir.classe.pk)

    # Récupérer la grille pour l'afficher à l'élève
    criteres = devoir.criteres.all()

    return render(request, 'edusoutien/soumettre_devoir.html', {
        'devoir': devoir,
        'criteres': criteres,
    })


@login_required
def corriger_devoir(request, soumission_pk):
    """Corriger une soumission avec la grille d'évaluation"""
    soumission = get_object_or_404(Soumission, pk=soumission_pk)
    profil = get_object_or_404(Profil, utilisateur=request.user)

    if not profil.est_enseignant():
        messages.error(request, "Accès refusé.")
        return redirect('tableau_de_bord')

    criteres = soumission.devoir.criteres.all()
    notes_existantes = {nc.critere.pk: nc for nc in soumission.notes_criteres.all()}

    if request.method == 'POST':
        total = 0.0

        # Supprimer les anciennes notes par critère
        soumission.notes_criteres.all().delete()

        # Sauvegarder les nouvelles notes par critère
        for critere in criteres:
            points_str = request.POST.get(f'points_{critere.pk}', '0')
            commentaire_critere = request.POST.get(f'commentaire_{critere.pk}', '')
            try:
                points = float(points_str)
                points = min(points, critere.points_max)  # Ne pas dépasser le max
            except:
                points = 0.0

            NoteCritere.objects.create(
                soumission=soumission,
                critere=critere,
                points_obtenus=points,
                commentaire=commentaire_critere
            )
            total += points

        # Commentaire général
        commentaire_general = request.POST.get('commentaire', '')

        # Mettre à jour la note finale et le commentaire
        soumission.note = round(total, 2)
        soumission.commentaire = commentaire_general
        soumission.save()

        messages.success(request, f"Correction enregistrée ! Note : {soumission.note}/20")
        return redirect('detail_classe', pk=soumission.devoir.classe.pk)

    return render(request, 'edusoutien/corriger_devoir.html', {
        'soumission': soumission,
        'criteres': criteres,
        'notes_existantes': notes_existantes,
    })


@login_required
def mes_notes(request):
    """Voir toutes ses notes (élève)"""
    profil = get_object_or_404(Profil, utilisateur=request.user)
    soumissions = Soumission.objects.filter(
        eleve=request.user,
        note__isnull=False
    ).order_by('-date_soumission')

    return render(request, 'edusoutien/mes_notes.html', {
        'soumissions': soumissions,
        'profil': profil
    })
