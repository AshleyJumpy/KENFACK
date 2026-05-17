// ===== base.js =====
// JavaScript commun à toutes les pages

// Faire disparaître les messages après 4 secondes
document.addEventListener('DOMContentLoaded', function() {

    // Récupérer tous les messages
    var messages = document.querySelectorAll('.message');

    messages.forEach(function(message) {
        // Après 4 secondes, faire disparaître le message
        setTimeout(function() {
            message.style.transition = 'opacity 0.5s';
            message.style.opacity = '0';

            // Supprimer l'élément après la transition
            setTimeout(function() {
                message.remove();
            }, 500);

        }, 4000);
    });

});
