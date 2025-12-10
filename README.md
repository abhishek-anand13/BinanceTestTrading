# Binance Futures Trading Bot

A CLI-based trading bot for Binance USDT-M Futures. This bot supports core order types (Market, Limit) and advanced strategies (Stop-Limit, OCO, TWAP, Grid) with robust logging and validation.

## Features
- **Core Orders**: Market and Limit orders.
- **Advanced Strategies**:
  - **Stop-Limit**: Trigger limit orders at specific stop prices.
  - **OCO (One-Cancels-the-Other)**: Place Take-Profit and Stop-Loss orders simultaneously.
  - **TWAP**: Time-Weighted Average Price execution for large orders.
  - **Grid**: Automated grid trading (Buy Low, Sell High) within a range.
- **Safety**: Input validation (Symbol, Quantity, Price) and detailed logging (`bot.log`).
- **Testnet Support**: Configured for Binance Futures Testnet by default.

## Setup

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Environment Configuration**
   - Copy `.env.example` to `.env`:
     ```bash
     cp .env.example .env
     ```
   - Edit `.env` and add your **Binance Futures Testnet** API Keys.
     ```
     BINANCE_API_KEY=your_testnet_api_key
     BINANCE_SECRET_KEY=your_testnet_secret_key
     BINANCE_BASE_URL=https://testnet.binancefuture.com
     ```
   - *Note: You can get Testnet keys from [testnet.binancefuture.com](https://testnet.binancefuture.com).*

## Usage

Run the scripts from the project root directory.

### Core Orders
**Market Order**
```bash
python src/market_orders.py BTCUSDT BUY 0.001
```

**Limit Order**
```bash
python src/limit_orders.py BTCUSDT BUY 0.001 50000
```

### Advanced Orders

**Stop-Limit Order**
```bash
# Symbol Side Quantity Price StopPrice
python src/advanced/stop_limit.py BTCUSDT SELL 0.001 49500 49000
```

**OCO Order**
```bash
# Symbol Side Quantity TakeProfitPrice StopLossPrice
python src/advanced/oco.py BTCUSDT BUY 0.001 55000 45000
```

**TWAP Strategy**
```bash
# Symbol Side TotalQty Duration(min) NumChunks
python src/advanced/twap.py BTCUSDT BUY 0.01 5 5
```

**Grid Strategy**
```bash
# Symbol QtyPerGrid LowerPrice UpperPrice NumLevels
python src/advanced/grid.py BTCUSDT 0.001 40000 50000 5
```

## Logs
All activities are logged to `bot.log` in the root directory.

## License
MIT
