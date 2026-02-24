# 📈 Optimización de Carteras con Monte Carlo (Modelo Markowitz)

Este proyecto implementa la **Teoría Moderna de Carteras de Harry Markowitz** utilizando una simulación de **Monte Carlo**. El script descarga datos reales de activos financieros y simula miles de combinaciones aleatorias de pesos para identificar los portafolios más eficientes en términos de riesgo y retorno.

## 🚀 Funcionalidades
- **Descarga Automatizada**: Obtiene precios de cierre ajustados desde Yahoo Finance (`yfinance`).
- **Simulación Masiva**: Genera 10,000 carteras aleatorias para cubrir el espectro de posibilidades de inversión.
- **Métricas Financieras**: Calcula el Retorno Esperado, la Volatilidad Anualizada y el Ratio de Sharpe.
- **Optimización**: Identifica automáticamente el portafolio de **Máximo Sharpe** (mayor eficiencia) y el de **Mínima Volatilidad** (menor riesgo).
- **Visualización Pro**: Genera un gráfico de la **Frontera Eficiente** con mapeo de colores.

## 📊 Visualización de Resultados
![Frontera Eficiente](frontera_eficiente.png)
*Gráfico generado por el script que muestra la relación entre riesgo (X) y retorno (Y).*

## 🛠️ Instalación y Uso

1. **Clonar el repositorio**:
   ```bash
   git clone [https://github.com/tu-usuario/nombre-del-repo.git](https://github.com/tu-usuario/nombre-del-repo.git)
   cd nombre-del-repo