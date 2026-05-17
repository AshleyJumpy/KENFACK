// ===== dashboard.js =====
// JavaScript pour le tableau de bord

document.addEventListener('DOMContentLoaded', function() {
    // Animer les cartes de classes
    var cartes = document.querySelectorAll('.carte-classe');
    cartes.forEach(function(carte, index) {
        carte.style.opacity = '0';
        setTimeout(function() {
            carte.style.transition = 'opacity 0.4s';
            carte.style.opacity = '1';
        }, index * 100);
    });
});
