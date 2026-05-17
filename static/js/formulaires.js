// ===== formulaires.js =====
// JavaScript pour les pages avec formulaires

document.addEventListener('DOMContentLoaded', function() {

    // ---- Vérification mot de passe en temps réel ----
    var champPassword1 = document.getElementById('id_password1');
    var champPassword2 = document.getElementById('id_password2');

    if (champPassword1 && champPassword2) {
        champPassword2.addEventListener('input', function() {
            if (champPassword2.value !== champPassword1.value) {
                champPassword2.style.borderColor = '#c0392b';
            } else {
                champPassword2.style.borderColor = '#27ae60';
            }
        });
    }

    // ---- Mettre en majuscule le code d'accès automatiquement ----
    var champCode = document.querySelector('input[name="code_acces"]');
    if (champCode) {
        champCode.addEventListener('input', function() {
            champCode.value = champCode.value.toUpperCase();
        });
    }

    // ---- Changer le style du radio sélectionné ----
    var radios = document.querySelectorAll('.choix-radio input[type="radio"]');
    radios.forEach(function(radio) {
        radio.addEventListener('change', function() {
            // Enlever le style actif de tous les labels
            document.querySelectorAll('.choix-radio').forEach(function(label) {
                label.style.borderColor = '#ddd';
                label.style.backgroundColor = '';
            });
            // Mettre le style actif sur le label sélectionné
            if (this.checked) {
                this.parentElement.style.borderColor = '#2980b9';
                this.parentElement.style.backgroundColor = '#eaf3fb';
            }
        });
    });

});
