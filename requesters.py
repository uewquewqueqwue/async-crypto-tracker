import aiohttp


class CoinGeckoClient:
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url = "https://api.coingecko.com/api/v3"
        self._session: aiohttp.ClientSession | None = None

    async def __aenter__(self):
        self._session = aiohttp.ClientSession()
        return self

    async def __aexit__(self, *args):
        await self._session.close()  # type: ignore

    async def get_prices(self, coin_ids: list[str]) -> dict:
        url = f"{self.base_url}/simple/price"
        params = {
            "vs_currencies": "usd",
            "ids": ",".join(coin_ids),
            "x_cg_demo_api_key": self.api_key,
        }

        async with self._session.get(url, params=params) as response:  # type: ignore
            if response.ok:
                return await response.json()
            raise RuntimeError(f"API error: {response.status}")
