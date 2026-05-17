// ===== classe.js =====
// JavaScript pour la page de détail d'une classe
// Gère les onglets (Cours / Devoirs / Élèves)

function afficherSection(nomSection) {

    // 1. Cacher toutes les sections
    var toutesLesSections = document.querySelectorAll('.section-onglet');
    toutesLesSections.forEach(function(section) {
        section.classList.remove('active');
    });

    // 2. Enlever le style actif de tous les onglets
    var tousLesOnglets = document.querySelectorAll('.onglet');
    tousLesOnglets.forEach(function(onglet) {
        onglet.classList.remove('actif');
    });

    // 3. Afficher la section demandée
    var sectionCible = document.getElementById('section-' + nomSection);
    if (sectionCible) {
        sectionCible.classList.add('active');
    }

    // 4. Mettre l'onglet en actif
    // On cherche l'onglet qui a appelé afficherSection avec ce nom
    tousLesOnglets.forEach(function(onglet) {
        if (onglet.getAttribute('onclick') === "afficherSection('" + nomSection + "')") {
            onglet.classList.add('actif');
        }
    });
}
