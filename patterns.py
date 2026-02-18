from abc import ABC, abstractmethod
from entities import PriceAlert, Portfolio
from requesters import CoinGeckoClient
import asyncio


class NotifierManager(ABC):
    @abstractmethod
    async def send_message_async(self, symbol: str, message: str):
        pass


class TelegramNotifier(NotifierManager):
    async def send_message_async(self, symbol: str, message: str):
        # Simulated sending
        print(f"Send in Telegram: {symbol} - {message}")
        await asyncio.sleep(0.5)


class PriceMonitor:
    def __init__(self, client: CoinGeckoClient, portfolio: Portfolio):
        super().__init__()
        self.client = client
        self.portfolio = portfolio
        self._observers: list[NotifierManager] = []
        self.alerts: list[PriceAlert] = []
        self.last_prices = {}

    def attach(self, observer: NotifierManager):
        self._observers.append(observer)

    def detach(self, observer: NotifierManager):
        self._observers.remove(observer)

    def add_alert(self, alert: PriceAlert):
        self.alerts.append(alert)

    async def check_prices(self):
        coin_names = [asset.name.lower() for asset in self.portfolio.assets]
        prices = await self.client.get_prices(coin_names)

        for alert in self.alerts:
            current_price = prices.get(alert.asset.name.lower(), {}).get("usd", 0)

            if alert.direction == ">" and current_price > alert.target:
                await self.notify_async(
                    alert.asset.symbol,
                    f"grew up to {current_price} (target: {alert.target})",
                )
            elif alert.direction == "<" and current_price < alert.target:
                await self.notify_async(
                    alert.asset.symbol,
                    f"dropped to {current_price} (target: {alert.target})",
                )

            self.last_prices[alert.asset.symbol] = current_price

    async def notify_async(self, symbol: str, message: str):
        for observer in self._observers:
            await observer.send_message_async(symbol, message)
