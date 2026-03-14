import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

# carregar dados
dados = pd.read_csv("dados_farmacia.csv")

# converter data
dados["data_validade"] = pd.to_datetime(dados["data_validade"])

hoje = datetime.today()

print("\nMedicamentos com estoque baixo:\n")

baixo_estoque = dados[dados["quantidade"] < 10]

for i in baixo_estoque["medicamento"]:
    print(f"⚠️ {i} está com estoque baixo")

print("\nMedicamentos próximos do vencimento:\n")

dados["dias_para_vencer"] = (dados["data_validade"] - hoje).dt.days

vencendo = dados[dados["dias_para_vencer"] < 90]

for i in vencendo["medicamento"]:
    print(f"⚠️ {i} está próximo do vencimento")

print("\nMedicamentos mais vendidos:\n")

mais_vendidos = dados.sort_values(by="vendas_mensais", ascending=False)

print(mais_vendidos[["medicamento", "vendas_mensais"]])

# gráfico de vendas

plt.bar(dados["medicamento"], dados["vendas_mensais"])

plt.title("Vendas Mensais de Medicamentos")
plt.xlabel("Medicamento")
plt.ylabel("Quantidade Vendida")

plt.show()