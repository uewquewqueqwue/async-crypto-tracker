from pydantic import BaseModel, Field
from typing import Literal
from log import logger
from requesters import CoinGeckoClient


class Asset(BaseModel):
    symbol: str = Field(min_length=3, max_length=5)
    name: str
    count: float = Field(gt=0)


class Portfolio(BaseModel):
    assets: list[Asset] = Field(min_length=1)
    cost: float = 0.0

    async def calculate_cost_async(self, client: CoinGeckoClient):
        logger.info("Getting prices")

        coin_names = [asset.name.lower() for asset in self.assets]

        prices = await client.get_prices(coin_names)

        total = 0.0
        for asset in self.assets:
            price_data = prices.get(asset.name.lower(), {})
            price = price_data.get("usd", 0)
            total += price * asset.count

        self.cost = total
        return self.cost


class PriceAlert(BaseModel):
    asset: Asset
    target: float
    direction: Literal[">", "<"] = Field(pattern=r"^[<>]$")
