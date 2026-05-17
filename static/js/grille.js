// ===== grille.js =====
// JavaScript pour la grille d'évaluation

// ---- Calculer le total des points ----
function calculerTotal() {
    var inputs = document.querySelectorAll('.input-critere-pts');
    var total = 0;

    inputs.forEach(function(input) {
        var valeur = parseFloat(input.value);
        if (!isNaN(valeur)) {
            total += valeur;
        }
    });

    // Afficher le total
    var affichage = document.getElementById('total-pts');
    if (affichage) {
        affichage.textContent = total;

        // Mettre en rouge si total dépasse 20
        if (total > 20) {
            affichage.style.color = '#e74c3c';
        } else if (total === 20) {
            affichage.style.color = '#27ae60';
        } else {
            affichage.style.color = 'white';
        }
    }
}

// ---- Ajouter une ligne de critère ----
function ajouterCritere() {
    var liste = document.getElementById('liste-criteres');

    var nouvelleLigne = document.createElement('div');
    nouvelleLigne.className = 'ligne-critere';

    nouvelleLigne.innerHTML = `
        <input type="text" name="critere_titre[]"
               placeholder="Ex: Organisation du travail" class="input-critere-titre">
        <input type="text" name="critere_description[]"
               placeholder="Description (facultatif)" class="input-critere-desc">
        <input type="number" name="critere_points[]"
               placeholder="Pts" min="0" max="20" step="0.5"
               class="input-critere-pts" onchange="calculerTotal()">
        <button type="button" class="btn-supprimer-critere" onclick="supprimerCritere(this)">✕</button>
    `;

    liste.appendChild(nouvelleLigne);
}

// ---- Supprimer une ligne de critère ----
function supprimerCritere(bouton) {
    var ligne = bouton.parentElement;
    var liste = document.getElementById('liste-criteres');

    // Garder au moins 1 critère
    if (liste.children.length > 1) {
        ligne.remove();
        calculerTotal();
    } else {
        alert("Vous devez avoir au moins un critère.");
    }
}

// ---- Remplir automatiquement une grille standard ----
function remplirGrilleAuto() {
    var titreDevoir = document.querySelector('input[name="titre"]');
    var descDevoir = document.querySelector('textarea[name="description"]');

    var titre = titreDevoir ? titreDevoir.value : '';
    var description = descDevoir ? descDevoir.value : '';

    if (!titre && !description) {
        alert("Remplissez d'abord le titre et la description du devoir.");
        return;
    }

    // Grille automatique par défaut (5 critères = 20 pts)
    var grille = [
        {titre: "Compréhension du sujet", desc: "L'élève a bien compris ce qui était demandé.", pts: 4},
        {titre: "Contenu et exactitude", desc: "Les informations sont correctes et complètes.", pts: 6},
        {titre: "Organisation et structure", desc: "Le travail est bien organisé.", pts: 4},
        {titre: "Expression et clarté", desc: "L'élève s'exprime clairement.", pts: 3},
        {titre: "Effort et originalité", desc: "L'élève a fourni un effort visible.", pts: 3},
    ];

    // Vider la liste actuelle
    var liste = document.getElementById('liste-criteres');
    liste.innerHTML = '';

    // Ajouter les critères générés
    grille.forEach(function(critere) {
        var ligne = document.createElement('div');
        ligne.className = 'ligne-critere';
        ligne.innerHTML = `
            <input type="text" name="critere_titre[]"
                   value="${critere.titre}" class="input-critere-titre">
            <input type="text" name="critere_description[]"
                   value="${critere.desc}" class="input-critere-desc">
            <input type="number" name="critere_points[]"
                   value="${critere.pts}" min="0" max="20" step="0.5"
                   class="input-critere-pts" onchange="calculerTotal()">
            <button type="button" class="btn-supprimer-critere" onclick="supprimerCritere(this)">✕</button>
        `;
        liste.appendChild(ligne);
    });

    calculerTotal();
}

// ---- Recalculer le total dans la page de correction ----
function recalculerTotal() {
    var inputs = document.querySelectorAll('.input-note-critere');
    var total = 0;

    inputs.forEach(function(input) {
        var valeur = parseFloat(input.value);
        if (!isNaN(valeur)) {
            total += valeur;
        }
    });

    var affichage = document.getElementById('note-finale-affichage');
    if (affichage) {
        affichage.textContent = Math.round(total * 10) / 10;

        // Couleur selon la note
        if (total >= 10) {
            affichage.style.color = '#2ecc71';
        } else {
            affichage.style.color = '#e74c3c';
        }
    }
}

// Calculer au chargement de la page si on est sur la page de correction
document.addEventListener('DOMContentLoaded', function() {
    recalculerTotal();
    calculerTotal();
});
