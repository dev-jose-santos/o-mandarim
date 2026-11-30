from flask import Flask, render_template, request, redirect, session
app = Flask(__name__)

app.secret_key = 'mandarim123'

perguntas = [
    {
        'pergunta': 'Qual é o nome do protagonista?',
        'opcoes': ['Teodoro', 'D. João', 'Duarte', 'Tibério'],
        'resposta': 'Teodoro'
    },
    {
        'pergunta': 'Quem escreveu O Mandarim?',
        'opcoes': ['Machado de Assis', 'Eça de Queirós',
                   'José de Alencar', 'Camilo Castelo Branco'],
        'resposta': 'Eça de Queirós'
    },
    {
        'pergunta': 'Em qual cidade Teodoro vive no início da obra?',
        'opcoes': ['Porto', 'Paris', 'Lisboa', 'Londres'],
        'resposta': 'Lisboa'
    },
        {
        'pergunta': 'Qual era a profissão de Teodoro?',
        'opcoes': ['Médico', 'Amanuense',
                   'Advogado', 'Comerciante'],
        'resposta': 'Amanuense'
    },
    {
        'pergunta': 'Qual é o nome do mandarim?',
        'opcoes': ['Li-Pao-Chang', 'Wang-Tu-Lin',
                   'Ti-Chin-Fu', 'Chin-Ho-Fu'],
        'resposta': 'Ti-Chin-Fu'
    },
    {
        'pergunta': 'A qual movimento literário Eça de Queirós '
                    'é associado?',
        'opcoes': ['Romantismo', 'Barroco', 'Modernismo', 'Realismo'],
        'resposta': 'Realismo'
    },
    {
        'pergunta': 'Qual destes lugares Teodoro visita em suas '
                    'viagens depois de ficar rico?',
        'opcoes': ['Roma', 'Egito', 'Madri', 'Viena'],
        'resposta': 'Egito'
    },
    {
        'pergunta': 'Em qual ministério Teodoro trabalhava?',
        'opcoes': ['Ministério da Marinha', 'Ministério da Fazenda',
                   'Ministério do Reino', 'Ministério da Justiça'],
        'resposta': 'Ministério do Reino'
    },
    {
        'pergunta': 'Quanto Teodoro ganhava por mês como funcionário?',
        'opcoes': ['5 mil réis', '60 mil réis',
                   '100 mil réis', '20 mil réis'],
        'resposta': '20 mil réis'
    },
    {
        'pergunta': 'O que Teodoro faz com seus milhões no final '
                    'da história?',
        'opcoes': ['Devolve à família do mandarim',
                   'Deixa tudo ao Diabo',
                   'Doa à Igreja',
                   'Distribui entre os pobres'],
        'resposta': 'Deixa tudo ao Diabo'
    }
]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/jogar')
def jogar():
    return render_template('historia.html')


@app.route('/decisao', methods=['POST'])
def decisao():

    escolha = request.form['escolha']

    if escolha == 'sim':
        return render_template('consequencia.html', escolha='sim')

    else:
        return render_template('consequencia.html', escolha='nao')


@app.route('/quiz')
def quiz():

    session['pontos'] = 0
    session['numero'] = 0

    return redirect('/pergunta')


@app.route('/pergunta')
def pergunta():

    numero = session['numero']

    if numero >= len(perguntas):
        return redirect('/resultado')

    return render_template(
        'pergunta.html',
        pergunta=perguntas[numero],
        numero=numero + 1,
        total=len(perguntas)
    )


@app.route('/responder', methods=['POST'])
def responder():

    resposta = request.form['resposta']

    numero = session['numero']

    if resposta == perguntas[numero]['resposta']:
        session['pontos'] += 1

    session['numero'] += 1

    return redirect('/pergunta')


@app.route('/resultado')
def resultado():

    pontos = session['pontos']

    return render_template(
        'resultado.html',
        pontos=pontos,
        total=len(perguntas)
    )


if __name__ == '__main__':
    app.run(debug=True)
