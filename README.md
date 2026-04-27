# Vault Trade

Vault Trade is an open-source, Python-powered automated trading bot for the Deriv platform. It implements the popular Martingale strategy on synthetic indices like the Volatility 100 Index. This project is designed for educational use, code learning, and small-scale auto-trading.

---

## ✨ Features

- **Martingale Trading Strategy:** Automatically increase your trade amount after each loss, then reset after a win.
- **Rise/Fall Trading:** Trades the "Rise" or "Fall" contract type in an alternating pattern.
- **Customizable Settings:** Set your base stake, martingale multiplier, profit target, and stop loss easily in your configuration.
- **Secure API Handling:** Requires the user to provide their own Deriv API token (never hard-coded).
- **Console Interface:** Simple terminal prompts; no graphical UI required.
- **Safety:** Stops trading if your target profit or stop loss is reached.

---

## 🚦 How It Works

1. **Startup:**
   - On first run, the bot checks for your Deriv API token (usually in a .env file). If not found, you're prompted to paste it securely.

2. **Connection:**
   - The bot connects to Deriv via secure WebSocket for real-time trading.

3. **Trade Cycle:**
   - Selects a market (e.g., Volatility 100 Index).
   - Alternates between "Rise" and "Fall" (Up/Down) trade types.
   - Places a trade with the current stake amount.
   - If the trade wins, profit is added and the stake resets to the base amount.
   - If the trade loses, the stake is multiplied (e.g., doubled) per the Martingale strategy in an attempt to recover the loss.
   - This process repeats until you hit your session's profit target or stop loss.

4. **Session End:**
   - Trading stops automatically if the bot hits your preset profit or loss limits.
   - All results and trades are displayed in your terminal.

---

## 🛡️ Security

- **API tokens are never uploaded or logged.**
- Users are responsible for safe trading—this bot is for educational/demo use.
- Always test with a Deriv demo account before going live!

---

## 🔧 Configuration

- All essential settings (stake, multiplier, limits) can be edited in `main.py`.
- API token is prompted at startup or can be stored privately in a `.env` file.

---

## 🚀 Quick Start

1. Clone this repo:
   ```bash
   git clone https://github.com/YOUR-USERNAME/vault_trade.git
   cd vault_trade
   ```

2. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the bot:
   ```bash
   python main.py
   ```

4. Enter your Deriv API token when prompted.

---

## 🤝 Contributing

Contributions, issues, and pull requests are welcome!  
Please test responsibly with a demo account.

---
