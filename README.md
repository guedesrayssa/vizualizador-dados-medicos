# Visualizador de Dados Médicos

Este projeto analisa e visualiza dados de exames médicos para explorar a relação entre doenças cardíacas, medidas corporais, marcadores sanguíneos e escolhas de estilo de vida.

## Descrição dos Dados

O conjunto de dados `medical_examination.csv` contém informações de pacientes com as seguintes variáveis:

| Recurso                     | Tipo                     | Variável    | Descrição                                             |
| --------------------------- | ------------------------ | ----------- | ----------------------------------------------------- |
| Idade                       | Característica objetiva  | age         | Idade em dias                                         |
| Altura                      | Característica objetiva  | height      | Altura em cm                                          |
| Peso                        | Característica objetiva  | weight      | Peso em kg                                            |
| Gênero                      | Característica objetiva  | gender      | Código categórico                                     |
| Pressão arterial sistólica  | Recurso de exame         | ap_hi       | Pressão sistólica                                     |
| Pressão arterial diastólica | Recurso de exame         | ap_lo       | Pressão diastólica                                    |
| Colesterol                  | Recurso de exame         | cholesterol | 1: normal, 2: acima do normal, 3: bem acima do normal |
| Glicose                     | Recurso de exame         | gluc        | 1: normal, 2: acima do normal, 3: bem acima do normal |
| Fumar                       | Característica subjetiva | smoke       | Binário (0/1)                                         |
| Ingestão de álcool          | Característica subjetiva | alco        | Binário (0/1)                                         |
| Atividade física            | Característica subjetiva | active      | Binário (0/1)                                         |
| Doença cardiovascular       | Variável de destino      | cardio      | Binário (0/1)                                         |

## Funcionalidades

### 1. Gráfico Categórico (`catplot.png`)

- Mostra contagens de resultados bons e ruins para as variáveis: cholesterol, gluc, alco, active, smoke e overweight
- Compara pacientes com e sem doença cardiovascular (cardio=0 e cardio=1)
- Utiliza gráficos de barras separados por categoria

### 2. Mapa de Calor (`heatmap.png`)

- Matriz de correlação entre todas as variáveis numéricas
- Dados limpos removendo valores incorretos:
  - Pressão diastólica ≤ pressão sistólica
  - Altura e peso entre percentis 2.5 e 97.5
- Máscara aplicada para mostrar apenas o triângulo inferior da matriz

## Processamento dos Dados

1. **Cálculo do IMC**: Adicionada coluna `overweight` baseada no IMC (peso/altura²)
2. **Normalização**: Valores de cholesterol e gluc convertidos para binários (0=normal, 1=acima do normal)
3. **Limpeza**: Remoção de outliers e valores inconsistentes

## Como Usar

1. Instale as dependências:

```bash
pip install -r requirements.txt
```

2. Execute o script principal:

```bash
python main.py
```

3. Os gráficos serão salvos como:
   - `catplot.png` - Gráfico categórico
   - `heatmap.png` - Mapa de calor

## Dependências

- pandas >= 1.3.0
- seaborn >= 0.11.0
- matplotlib >= 3.4.0
- numpy >= 1.21.0

## Estrutura do Código

- `medical_data_visualizer.py`: Contém as funções principais de visualização
- `main.py`: Script principal para executar as visualizações
- `medical_examination.csv`: Conjunto de dados dos exames médicos
- `requirements.txt`: Lista de dependências do projeto
