import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import yfinance as yf

# 1. Configuración y Descarga de Datos
tickers = ["AAPL", "MSFT", "GOOGL", "AMZN", "TSLA"]
df = yf.download(tickers, start="2023-01-01", end="2026-01-01", interval="1d", auto_adjust=True)['Close'].dropna()

# 2. Cálculos Estadísticos
porcentual_diario = df.pct_change()
retorno_medio_anual = porcentual_diario.mean() * 252
matriz_covarianza = porcentual_diario.cov() * 252

# 3. Simulación de Monte Carlo
rendimientos, volatilidades, ratios_sharpe, w = [], [], [], []
num_portfolios = 10000
rng = np.random.default_rng(42)

for i in range(num_portfolios):
    pesos = rng.random(size=len(tickers))
    pesos_norm = pesos / np.sum(pesos)
    w.append(pesos_norm)
    
    # Métricas del portafolio
    rendimiento = np.dot(pesos_norm, retorno_medio_anual)
    volatilidad = np.sqrt(pesos_norm @ matriz_covarianza @ pesos_norm)
    
    rendimientos.append(rendimiento)
    volatilidades.append(volatilidad)
    ratios_sharpe.append(rendimiento / volatilidad)

# 4. Estructuración de Resultados
data = {'Retorno': rendimientos, 'Volatilidad': volatilidades, 'Sharpe': ratios_sharpe}
for i, ticker in enumerate(tickers):
    data[ticker] = [peso[i] for peso in w]

portafolios_df = pd.DataFrame(data)

# 5. Localización de Carteras Clave
max_sharpe = portafolios_df.loc[portafolios_df['Sharpe'].idxmax()]
min_vol = portafolios_df.loc[portafolios_df['Volatilidad'].idxmin()]

# 6. Visualización
plt.figure(figsize=(12, 7))
scatter = plt.scatter(portafolios_df['Volatilidad'], portafolios_df['Retorno'], 
                      c=portafolios_df["Sharpe"], cmap='viridis', alpha=0.4, s=10)
plt.colorbar(scatter, label='Ratio de Sharpe')

plt.scatter(max_sharpe['Volatilidad'], max_sharpe['Retorno'], color='red', marker='*', s=250, label='Máximo Sharpe')
plt.scatter(min_vol['Volatilidad'], min_vol['Retorno'], color='blue', marker='*', s=250, label='Mínimo Volatilidad')

plt.title('Frontera Eficiente: Simulación de Monte Carlo', fontsize=16)
plt.xlabel('Volatilidad (Riesgo anualizado)', fontsize=12)
plt.ylabel('Retorno Esperado (Anualizado)', fontsize=12)
plt.legend(labelspacing=1.2)
plt.grid(True, linestyle='--', alpha=0.5)

# GUARDAR LA IMAGEN PARA GITHUB
plt.savefig('frontera_eficiente.png')

# 7. Informe Final
print(f"""
--- RESULTADOS DE LA OPTIMIZACIÓN ---
Ratio de Sharpe más alto: {max_sharpe['Sharpe']:.2f}

ASIGNACIÓN ÓPTIMA:
AAPL:  {max_sharpe['AAPL']:.2%}
MSFT:  {max_sharpe['MSFT']:.2%}
GOOGL: {max_sharpe['GOOGL']:.2%}
AMZN:  {max_sharpe['AMZN']:.2%}
TSLA:  {max_sharpe['TSLA']:.2%}

MÉTRICAS:
Retorno esperado: {max_sharpe['Retorno']:.2%}
Volatilidad:       {max_sharpe['Volatilidad']:.2%}
""")

plt.show()
