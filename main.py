import asyncio
from log import logger
from entities import Portfolio, Asset, PriceAlert
from patterns import TelegramNotifier, PriceMonitor
from requesters import CoinGeckoClient
from dotenv import load_dotenv
import os

load_dotenv()


async def main():
    logger.info("🚀 Start simple crypto-tracker")

    assets = [
        Asset(symbol="BTC", name="bitcoin", count=0.5),
        Asset(symbol="ETH", name="ethereum", count=2),
        Asset(symbol="USDT", name="tether", count=1000),
    ]
    portfolio = Portfolio(assets=assets)

    async with CoinGeckoClient(os.getenv("API_KEY", "")) as client:
        total = await portfolio.calculate_cost_async(client)
        logger.info(f"Portfolio value: ${total:.2f}")

        monitor = PriceMonitor(client, portfolio)

        telegram = TelegramNotifier()
        monitor.attach(telegram)

        alerts = [
            PriceAlert(asset=assets[0], target=60000, direction=">"),
            PriceAlert(asset=assets[1], target=2000, direction=">"),
            PriceAlert(asset=assets[2], target=1.01, direction="<"),
        ]

        for alert in alerts:
            monitor.add_alert(alert)
            logger.info(
                f"Added alert: {alert.asset.symbol} {alert.direction} {alert.target}"
            )

        logger.info("Start monitoring")

        try:
            while True:
                await monitor.check_prices()
                await asyncio.sleep(10)

        except KeyboardInterrupt:
            logger.info("Canceling work")
        except asyncio.CancelledError:
            logger.info("Canceling work")
        finally:
            logger.info("Completion of work")


if __name__ == "__main__":
    asyncio.run(main())
