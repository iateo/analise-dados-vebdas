# Análise de Vendas

Este projeto consiste em um script em Python para realizar a análise de um relatório anual de vendas a partir de um arquivo Excel (`Vendas.xlsx`).

## Funcionalidades
O script `analisevendas.py` automatiza os seguintes processos:
- **Desempenho Anual:** Soma a quantidade de unidades vendidas ao longo de 12 meses (Janeiro a Dezembro) para cada produto.
- **Cálculo de Receita:** Multiplica o total de unidades vendidas pelo valor unitário de venda, calculando a receita bruta gerada por cada produto.
- **Rankings em Texto:**
  - Top 5 produtos com melhor desempenho anual (em unidades).
  - Ranking de produtos que geraram maior receita.
  - Ranking de categorias que geraram maior receita.
- **Visualização de Dados (Gráficos):** Gera dois gráficos utilizando a biblioteca `matplotlib` para facilitar a visualização gerencial:
  1. Gráfico de barras com a receita total por categoria.
  2. Gráfico de barras com o Top 5 de produtos mais vendidos.

## Pré-requisitos
Para rodar este projeto, você precisará ter o Python instalado em sua máquina, além das seguintes bibliotecas:
- `pandas` (Manipulação e análise dos dados)
- `openpyxl` (Leitura de arquivos `.xlsx` do Excel)
- `matplotlib` (Geração dos gráficos)

Se estiver usando um ambiente virtual, você pode instalar as dependências rodando o comando abaixo no terminal:
```powershell
pip install pandas openpyxl matplotlib
```

## Como Executar
1. Certifique-se de que o arquivo base de dados `Vendas.xlsx` está no mesmo diretório do script.
2. Abra o terminal na pasta do projeto (ative o seu ambiente virtual, se aplicável, com `.\.venv\Scripts\Activate.ps1`).
3. Execute o comando:
```powershell
python analisevendas.py
```
4. Os resultados em texto e os rankings aparecerão no seu terminal. Logo em seguida, uma janela interativa se abrirá exibindo os dois gráficos gerados.
