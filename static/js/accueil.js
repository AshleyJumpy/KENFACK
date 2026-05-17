// ===== accueil.js =====
// JavaScript pour la page d'accueil seulement

// Animer les cartes au chargement
document.addEventListener('DOMContentLoaded', function() {

    // Récupérer toutes les cartes
    var cartes = document.querySelectorAll('.carte-fonctionnalite');

    // Faire apparaître chaque carte avec un délai
    cartes.forEach(function(carte, index) {
        carte.style.opacity = '0';
        carte.style.transform = 'translateY(20px)';
        carte.style.transition = 'opacity 0.5s, transform 0.5s';

        setTimeout(function() {
            carte.style.opacity = '1';
            carte.style.transform = 'translateY(0)';
        }, index * 200); // 200ms de délai entre chaque carte
    });

});
