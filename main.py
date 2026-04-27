"""
VaultTrade - Main bot application
Automated Martingale trading bot for Deriv
"""

import os
import json
import time
import getpass
from datetime import datetime
from dotenv import load_dotenv
import config
from deriv_api import DerivAPI


class VaultTrade:
    """Main trading bot class"""

    def __init__(self, api_token: str):
        self.api = DerivAPI(api_token)
        self.current_stake = config.BASE_STAKE
        self.session_profit = 0.0
        self.session_loss = 0.0
        self.trades = []
        self.current_contract = config.CONTRACT_TYPE
        self.should_stop = False

    def start(self) -> bool:
        """Initialize bot and connect to Deriv"""
        print("\n" + "=" * 50)
        print("🚀 VaultTrade Bot Starting...")
        print("=" * 50 + "\n")

        # Check PIN if required
        if config.REQUIRE_PIN:
            if not self._verify_pin():
                print("❌ PIN verification failed. Exiting.")
                return False

        # Connect to API
        print("🔗 Connecting to Deriv API...")
        if not self.api.connect():
            return False

        # Get account balance
        balance = self.api.get_account_balance()
        print(f"💰 Account Balance: ${balance:.2f}\n")

        return True

    def _verify_pin(self) -> bool:
        """Verify PIN before trading"""
        pin = getpass.getpass("🔐 Enter PIN to start trading: ")
        return pin == config.PIN_CODE

    def run_trading_loop(self):
        """Main trading loop"""
        print(f"📈 Starting trading session...")
        print(f"   Base Stake: ${config.BASE_STAKE}")
        print(f"   Martingale Multiplier: {config.MARTINGALE_MULTIPLIER}x")
        print(f"   Target Profit: ${config.TARGET_PROFIT}")
        print(f"   Stop Loss: ${config.STOP_LOSS}\n")

        start_time = time.time()

        try:
            while not self.should_stop:
                # Check session duration
                if config.SESSION_DURATION > 0:
                    elapsed = time.time() - start_time
                    if elapsed > config.SESSION_DURATION:
                        print("⏰ Session duration reached. Stopping...")
                        break

                # Check profit/loss limits
                if self.session_profit >= config.TARGET_PROFIT:
                    print(f"🎉 Target profit reached: ${self.session_profit:.2f}")
                    break

                if self.session_loss >= config.STOP_LOSS:
                    print(f"⚠️ Stop loss reached: ${self.session_loss:.2f}")
                    break

                # Place trade
                self._execute_trade()

                # Wait between trades
                time.sleep(6)  # Account for 5s contract + 1s buffer

        except KeyboardInterrupt:
            print("\n⛔ Trading stopped by user")
        except Exception as e:
            print(f"❌ Error during trading: {e}")
        finally:
            self.stop()

    def _execute_trade(self):
        """Execute a single trade"""
        print(
            f"\n📊 Trade #{len(self.trades) + 1} | Stake: ${self.current_stake:.2f} | Type: {self.current_contract}"
        )

        try:
            # Place trade
            result = self.api.place_trade(
                amount=self.current_stake, contract_type=self.current_contract
            )

            if result and "buy" in result:
                trade_info = {
                    "timestamp": datetime.now().isoformat(),
                    "trade_number": len(self.trades) + 1,
                    "type": self.current_contract,
                    "stake": self.current_stake,
                    "contract_id": result.get("buy", {}).get("contract_id"),
                }

                self.trades.append(trade_info)

                # Simulate trade result (in real implementation, wait for contract result)
                # For demo: randomly win/lose
                import random

                won = random.choice([True, False])

                if won:
                    profit = self.current_stake
                    self.session_profit += profit
                    self.current_stake = config.BASE_STAKE  # Reset stake
                    print(f"✅ Trade WON! +${profit:.2f} | Session Profit: ${self.session_profit:.2f}")
                else:
                    loss = self.current_stake
                    self.session_loss += loss
                    # Increase stake for next trade (Martingale)
                    self.current_stake = min(
                        self.current_stake * config.MARTINGALE_MULTIPLIER,
                        config.MAX_STAKE,
                    )
                    print(f"❌ Trade LOST. -${loss:.2f} | Session Loss: ${self.session_loss:.2f}")

                # Alternate contract type
                if config.AUTO_ALTERNATE:
                    self.current_contract = (
                        "FALL" if self.current_contract == "RISE" else "RISE"
                    )

                # Save trade history
                if config.LOG_TRADES:
                    self._save_trade_history()

            else:
                print("⚠️ Failed to place trade")

        except Exception as e:
            print(f"❌ Trade execution error: {e}")

    def _save_trade_history(self):
        """Save trade history to JSON file"""
        try:
            with open(config.LOG_FILE, "w") as f:
                json.dump(
                    {
                        "session_profit": self.session_profit,
                        "session_loss": self.session_loss,
                        "trades": self.trades,
                    },
                    f,
                    indent=2,
                )
        except Exception as e:
            print(f"⚠️ Failed to save trade history: {e}")

    def stop(self):
        """Stop bot and cleanup"""
        print("\n" + "=" * 50)
        print("🛑 Stopping VaultTrade Bot")
        print("=" * 50)
        print(f"📊 Session Summary:")
        print(f"   Total Trades: {len(self.trades)}")
        print(f"   Profit: ${self.session_profit:.2f}")
        print(f"   Loss: ${self.session_loss:.2f}")
        print(f"   Net: ${self.session_profit - self.session_loss:.2f}\n")

        self.api.disconnect()
        self.should_stop = True


def main():
    """Main entry point"""
    load_dotenv()

    # Get API token
    api_token = os.getenv("DERIV_API_TOKEN")

    if not api_token or api_token == "your_api_token_here":
        api_token = input("🔑 Enter your Deriv API token: ").strip()

    if not api_token:
        print("❌ API token is required. Exiting.")
        return

    # Initialize and start bot
    bot = VaultTrade(api_token)

    if bot.start():
        bot.run_trading_loop()


if __name__ == "__main__":
    main()
