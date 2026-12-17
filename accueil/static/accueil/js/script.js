
/* =========================================
   SUNUJOB - SCRIPT PRINCIPAL
   ========================================= */

document.addEventListener("DOMContentLoaded", function () {

    // 1. MENU MOBILE
    const menuToggle = document.getElementById("menu-toggle");
    const navMenu = document.getElementById("nav-menu");

    if (menuToggle && navMenu) {

        menuToggle.addEventListener("click", function () {
            navMenu.classList.toggle("active");

            const menuOuvert = navMenu.classList.contains("active");

            menuToggle.setAttribute(
                "aria-expanded",
                menuOuvert ? "true" : "false"
            );

            menuToggle.setAttribute(
                "aria-label",
                menuOuvert ? "Fermer le menu" : "Ouvrir le menu"
            );

            menuToggle.textContent = menuOuvert ? "✕" : "☰";
        });

        // Fermer le menu après un clic sur un lien
        navMenu.querySelectorAll("a").forEach(function (lien) {
            lien.addEventListener("click", function () {
                navMenu.classList.remove("active");
                menuToggle.textContent = "☰";
                menuToggle.setAttribute("aria-expanded", "false");
                menuToggle.setAttribute("aria-label", "Ouvrir le menu");
            });
        });

        // Fermer le menu si on clique à l'extérieur
        document.addEventListener("click", function (event) {
            const clicDansMenu = navMenu.contains(event.target);
            const clicSurBouton = menuToggle.contains(event.target);

            if (!clicDansMenu && !clicSurBouton) {
                navMenu.classList.remove("active");
                menuToggle.textContent = "☰";
                menuToggle.setAttribute("aria-expanded", "false");
                menuToggle.setAttribute("aria-label", "Ouvrir le menu");
            }
        });
    }


    // 2. DÉFILEMENT FLUIDE DES LIENS INTERNES
    document.querySelectorAll('a[href^="#"]').forEach(function (lien) {

        lien.addEventListener("click", function (event) {

            const cibleId = this.getAttribute("href");

            if (!cibleId || cibleId === "#") {
                return;
            }

            const cible = document.querySelector(cibleId);

            if (cible) {
                event.preventDefault();

                cible.scrollIntoView({
                    behavior: "smooth",
                    block: "start"
                });
            }
        });
    });


    // 3. VALIDATION DU FORMULAIRE DE RECHERCHE
    const searchForm = document.getElementById("search-form");

    if (searchForm) {
        searchForm.addEventListener("submit", function (event) {

            const metier = document.getElementById("metier");
            const lieu = document.getElementById("lieu");

            if (metier && lieu) {
                const recherche = metier.value.trim();
                const localisation = lieu.value.trim();

                // Autoriser une recherche par métier OU par localisation.
                // Le formulaire peut aussi être envoyé sans filtre.
                if (recherche.length > 100 || localisation.length > 100) {
                    event.preventDefault();
                    alert("Veuillez saisir une recherche de 100 caractères maximum.");
                }
            }
        });
    }


    // 4. ANIMATION DES CARTES AU DÉFILEMENT
    const cartes = document.querySelectorAll(
        ".service-card, .step"
    );

    if ("IntersectionObserver" in window) {

        const observateur = new IntersectionObserver(
            function (entrees, observer) {

                entrees.forEach(function (entree) {

                    if (entree.isIntersecting) {
                        entree.target.classList.add("visible");
                        observer.unobserve(entree.target);
                    }

                });

            },
            {
                threshold: 0.15
            }
        );

        cartes.forEach(function (carte) {
            observateur.observe(carte);
        });

    } else {
        cartes.forEach(function (carte) {
            carte.classList.add("visible");
        });
    }


    // 5. ANNÉE AUTOMATIQUE DANS LE FOOTER
    const footerYear = document.querySelector(".footer-bottom");

    if (footerYear) {
        const annee = new Date().getFullYear();

        footerYear.textContent =
            "© " + annee + " SunuJob. Tous droits réservés.";
    }


    // 6. VÉRIFICATION DU CHARGEMENT DE L'IMAGE HERO
    const heroImage = document.querySelector(".hero-image img");

    if (heroImage) {
        heroImage.addEventListener("error", function () {
            console.warn(
                "Image SunuJob introuvable. Vérifiez le chemin dans le dossier img."
            );
        });
    }

});
