
document.addEventListener("DOMContentLoaded", function () {

    console.log("GameLoop cargado correctamente");

    const enlaces = document.querySelectorAll(".menu a");

    enlaces.forEach(function (enlace) {

        if (enlace.href === window.location.href) {
            enlace.classList.add("activo");
        }

    });

});
