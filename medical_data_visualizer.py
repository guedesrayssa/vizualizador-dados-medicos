import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# 1. Importar os dados medical_examination.csv e atribuir à variável df
df = pd.read_csv('medical_examination.csv')

# 2. Adicionar uma coluna overweight aos dados
# Calcular IMC: peso(kg) / altura(m)²
# Se IMC > 25, então sobrepeso = 1, senão = 0
df['overweight'] = (df['weight'] / ((df['height'] / 100) ** 2) > 25).astype(int)

# 3. Normalizar os dados - tornar 0 sempre bom e 1 sempre ruim
# Para cholesterol e gluc: se valor = 1, definir como 0; se > 1, definir como 1
df['cholesterol'] = (df['cholesterol'] > 1).astype(int)
df['gluc'] = (df['gluc'] > 1).astype(int)

# 4. Desenhar o gráfico categórico na função draw_cat_plot
def desenhar_grafico_categorico():
    # 5. Criar um DataFrame para o gráfico categórico usando pd.melt
    # Valores de cholesterol, gluc, smoke, alco, active, e overweight na variável df_cat
    df_cat = pd.melt(df, id_vars=['cardio'], 
                     value_vars=['cholesterol', 'gluc', 'smoke', 'alco', 'active', 'overweight'],
                     var_name='variavel', value_name='valor')

    # 6. Agrupar e reformatar os dados df_cat para dividi-los por cardio
    # Exibir as contagens de cada recurso
    # Renomear uma das colunas para que catplot funcione corretamente
    df_cat = df_cat.groupby(['cardio', 'variavel', 'valor']).size().reset_index(name='contagem')

    # 7. Converter os dados em formato longo e criar um gráfico que mostre as contagens
    # dos valores dos recursos categóricos usando sns.catplot()
    fig = sns.catplot(data=df_cat, x='variavel', y='contagem', hue='valor', 
                      col='cardio', kind='bar').fig

    # 8. Obter o valor da saída e armazenar na variável fig
    # (já feito acima)

    # 9. Salvar a figura
    fig.savefig('catplot.png')
    return fig

# 10. Desenhar o Mapa de Calor na função draw_heat_map
def desenhar_mapa_calor():
    # 11. Limpar os dados na variável df_heat filtrando segmentos de pacientes incorretos
    df_heat = df[
        # Pressão diastólica é menor ou igual à sistólica
        (df['ap_lo'] <= df['ap_hi']) &
        # Altura está entre percentis 2.5 e 97.5
        (df['height'] >= df['height'].quantile(0.025)) &
        (df['height'] <= df['height'].quantile(0.975)) &
        # Peso está entre percentis 2.5 e 97.5
        (df['weight'] >= df['weight'].quantile(0.025)) &
        (df['weight'] <= df['weight'].quantile(0.975))
    ].copy()

    # 12. Calcular a matriz de correlação e armazenar na variável corr
    corr = df_heat.corr()

    # 13. Gerar uma máscara para o triângulo superior e armazenar na variável mask
    mask = np.triu(np.ones_like(corr, dtype=bool))

    # 14. Montar a figura matplotlib
    fig, ax = plt.subplots(figsize=(12, 10))

    # 15. Traçar a matriz de correlação usando sns.heatmap()
    sns.heatmap(corr, mask=mask, annot=True, fmt='.1f', center=0,
                square=True, linewidths=0.5, cbar_kws={"shrink": 0.8}, ax=ax)

    # 16. Salvar a figura
    fig.savefig('heatmap.png')
    return fig

# Funções com nomes em inglês para compatibilidade com os testes
def draw_cat_plot():
    return desenhar_grafico_categorico()

def draw_heat_map():
    return desenhar_mapa_calor()
