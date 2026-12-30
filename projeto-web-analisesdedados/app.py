from flask import Flask, render_template, request
import pandas as pd
from analises import total_vendido, ranking_categoria, melhor_categoria, porcentagem_valor_total

#Ajuda o Flask à encontrar as pastas templates e static
app = Flask(__name__)

@app.route("/")
def inicio():
    return render_template("index.html")

#Metodo Post é usado para enviar dados, como a pergunta e o arquivo
@app.route("/analisar", methods=["POST"])

#Pega o arquivo enviado e o transforma em um DataFrame, a tabela do pandas
def perguntar():
    df = pd.read_csv(request.files["arquivo"])
    total = total_vendido(df)
    categoria = ranking_categoria(df)
    categoria_1 = melhor_categoria(df)
    porcentagem = porcentagem_valor_total(df)
    return( 
        f"O total vendido: R$ {total}.<br>" 
        f"Ranking das melhores categorias <br>{categoria.to_html(index=False)}<br>"
        f"A melhor categoria: {categoria_1}<br>"
        f"Obetendo {porcentagem:.2f}% do valor total vendido"
    )


if __name__ == "__main__":
    app.run(debug=True)
