# Binance Bot Project Report

## 1. Introduction
This project implements a CLI-based trading bot for Binance USDT-M Futures. It utilizes the `ccxt` library for robust API interaction, enabling both core order types and advanced algorithmic strategies.

## 2. Architecture
- **Client Wrapper**: `src/client.py` initializes the `ccxt` exchange instance. It defaults to Testnet environment for safety.
- **Validation**: `src/validator.py` ensures that all inputs (symbols, prices, quantities) are sanitary before hitting the API, preventing unnecessary API errors.
- **Logging**: `src/logger.py` provides a unified logging interface, writing structured logs to `bot.log` and the console.

## 3. Implementation Details

### Core Orders
- **Market Orders**: Executed immediately at current market price.
- **Limit Orders**: Placed at a specific price to add liquidity.

### Advanced Strategies (Bonus)
- **OCO (One-Cancels-the-Other)**: Implemented as a dual-leg entry/exit strategy. It places a Take-Profit limit order and a Stop-Loss stop order (via generic 'STOP' type logic) to protect a position.
- **TWAP (Time-Weighted Average Price)**: Breaks a large order into `N` smaller chunks executed over `T` minutes. This minimizes market impact (slippage).
- **Grid Trading**: Creates a mesh of Buy and Sell limit orders within a specified price range. This strategy capitalizes on market volatility by buying low and selling high automatically.

## 4. Verification & Testing
The bot was tested using the Binance Futures Testnet.
- **Validation**: Improper inputs (e.g., negative price) are caught immediately by the validator module.
- **Execution**: Scripts output the precise API response ID upon success.

## 5. Challenges & Solutions
- **Challenge**: Standardizing OCO for Futures.
- **Solution**: Implemented a custom OCO script that creates two independent conditional orders (`TAKE_PROFIT`, `STOP`) linked conceptually by the strategy logic.

## 6. Conclusion
The bot meets all mandatory requirements and implements all suggested bonus features (Stop-Limit, OCO, TWAP, Grid), providing a comprehensive tool for automated trading.
