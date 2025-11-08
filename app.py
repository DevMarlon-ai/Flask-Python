# app.py

# 1. Importações (só precisamos destas duas por enquanto)
from flask import Flask, render_template, request, redirect, url_for

# 2. Criação do aplicativo Flask
app = Flask(__name__)

# 3. Nosso "banco de dados" são apenas dados de exemplo para começar.
banco_de_tarefas_estatico = [
    "Estudar Python",
    "Aprender sobre Flask",
    "Fazer o almoço"
]


# 4. Rota principal ("/") - Apenas "Read" (Ler)
@app.route('/', methods=['GET','POST'])
def index():
#se ele quer cadastrar:
    if request.method == 'POST':
        nova_tarefa = request.form['tarefa']

        banco_de_tarefas_estatico.append(nova_tarefa)
#recarregar pagina 
        return redirect(url_for('index'))

    # "R" (Read) - Apenas exibe os dados estáticos
    # Enviamos nossa lista estática para o template
    return render_template('index.html', tarefas=banco_de_tarefas_estatico)
# app.py (ADICIONANDO ESTA ROTA)

# 5. Rota para deletar ("/deletar/<index>")
@app.route('/deletar/<int:index>')
def deletar(index):
    # "D" (Delete) - Remover uma tarefa pelo seu índice

    # Verifica se o índice (posição) é válido
    if 0 <= index < len(banco_de_tarefas_estatico):
        banco_de_tarefas_estatico.pop(index) # .pop() remove o item da lista pelo índice

    # Redireciona de volta para a página principal
    return redirect(url_for('index'))
# 5. Executando o servidor
if __name__ == '__main__':
    app.run(debug=True)
