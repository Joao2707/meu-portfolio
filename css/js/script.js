const abrirCertificados = document.getElementById("abrir-certificados");

const modalCertificados = document.getElementById("modal-certificados");

const fecharModal = document.getElementById("fechar-modal");

const btnCursosLivres = document.getElementById("btn-cursos-livres");

const btnCursosTecnicos = document.getElementById("btn-cursos-tecnicos");

const cursosLivres = document.getElementById("cursos-livres");

const cursosTecnicos = document.getElementById("cursos-tecnicos");

// ABRIR A JANELA

abrirCertificados.addEventListener("click", function(event){

    event.preventDefault();

    modalCertificados.classList.add("ativo");

});

// FECHAR A JANELA

fecharModal.addEventListener("click", function(){

    modalCertificados.classList.remove("ativo");

});

// IR PARA CURSOS LIVRES

btnCursosLivres.addEventListener("click", function() {

    modalCertificados.classList.remove("ativo");

    cursosLivres.scrollIntoView({

        behavior: "smooth"

    });

});

// IR PARA CURSOS TÉCNICOS

btnCursosTecnicos.addEventListener("click", function() {

    modalCertificados.classList.remove("ativo");

    cursosTecnicos.scrollIntoView({

        behavior: "smooth"

    });

});

// FECHAR AO CLICAR FORA DA JANELA

modalCertificados.addEventListener("click", function(event){

    if (event.target === modalCertificados) {

        modalCertificados.classList.remove("ativo");

    }

});