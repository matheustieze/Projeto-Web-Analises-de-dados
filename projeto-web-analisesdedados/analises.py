def total_vendido(df):
    return int(df["valor"].sum())


def ranking_categoria(df):
    return (df.groupby("categoria")["valor"]
    .sum()
    .sort_values(ascending = False)
    .reset_index())

def melhor_categoria(df):
    return df.groupby("categoria")["valor"].sum().idxmax()

def porcentagem_valor_total(df):
    vendas = df.groupby("categoria")["valor"].sum()
    total = df["valor"].sum()
    valor = vendas.max()
    percentual = valor / df["valor"].sum() * 100
    return percentual
