const opcoes = document.querySelectorAll('.opcao');

opcoes.forEach(function (opcao) {

    opcao.addEventListener('click', function () {

        opcoes.forEach(function (item) {
            item.classList.remove('selecionada');
        });

        opcao.classList.add('selecionada');

    });

});
