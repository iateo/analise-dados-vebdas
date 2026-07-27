# Produtos com melhor desempenho anual
# Ranking de produtos por receita
# Ranking categorias por receita

import pandas as pd
import matplotlib.pyplot as plt 
import openpyxl 

# Configurações do Pandas para melhor visualização
pd.set_option('display.max_columns', None)
pd.set_option('display.float_format', 'R$ {:,.2f}'.format)

tabela_vendas = pd.read_excel("vendas.xlsx")

meses = ['Jan', 'Fev', 'Mar', 'Abr', 'Mai', 'Jun', 'Jul', 'Ago', 'Set', 'Out', 'Nov', 'Dez']
tabela_vendas['Total_Unidades'] = tabela_vendas[meses].sum(axis=1)

tabela_vendas['Receita_Total'] = tabela_vendas['Total_Unidades'] * tabela_vendas['Venda (R$)']
 
ranking_produtos_receita = tabela_vendas[['Produto', 'Total_Unidades', 'Receita_Total']].sort_values(by='Receita_Total', ascending=False)

ranking_categorias_receita = tabela_vendas.groupby('Categoria')['Receita_Total'].sum().reset_index().sort_values(by='Receita_Total', ascending=False)

print("\n=== Produtos com Melhor Desempenho Anual (Unidades) ===")
print(tabela_vendas[['Produto', 'Total_Unidades']].sort_values(by='Total_Unidades', ascending=False).head(5))

print("\n=== Ranking de Produtos por Receita ===")
print(ranking_produtos_receita.head())

print("\n=== Ranking de Categorias por Receita ===")
print(ranking_categorias_receita)

# --- Gerando Gráficos com Matplotlib ---
plt.figure(figsize=(14, 6))

# Gráfico 1: Receita por Categoria
plt.subplot(1, 2, 1)
plt.bar(ranking_categorias_receita['Categoria'], ranking_categorias_receita['Receita_Total'], color='royalblue')
plt.title('Receita Total por Categoria', fontsize=14)
plt.xticks(rotation=45, ha='right')
plt.ylabel('Receita (R$)')

# Gráfico 2: Top 5 Produtos (Unidades)
plt.subplot(1, 2, 2)
top5_unidades = tabela_vendas[['Produto', 'Total_Unidades']].sort_values(by='Total_Unidades', ascending=False).head(5)
plt.bar(top5_unidades['Produto'], top5_unidades['Total_Unidades'], color='seagreen')
plt.title('Top 5 Produtos Mais Vendidos (Unidades)', fontsize=14)
plt.xticks(rotation=45, ha='right')
plt.ylabel('Unidades Vendidas')

# Ajusta os espaços para os textos não ficarem cortados
plt.tight_layout()

# Exibe a janela com os gráficos
plt.show()
