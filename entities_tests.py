import pytest
from entities import Asset, Portfolio, PriceAlert


def test_valid_asset():
    asset = Asset(symbol="AST", name="Asset", count=100)

    assert asset.symbol == "AST"
    assert asset.name == "Asset"
    assert asset.count == 100


def test_invalid_asset():
    with pytest.raises(ValueError):
        Asset(symbol=10, name="Asset", count=100)  # type: ignore

    with pytest.raises(ValueError):
        Asset(symbol="AST", name="Asset", count=-100)

    with pytest.raises(ValueError):
        Asset(symbol="ASSETASSET", name="Asset", count=100)


def test_valid_portfolio():
    assets = [
        Asset(symbol="AST", name="Asset", count=100),
    ]

    portfolio = Portfolio(
        assets=assets,
        cost=122,
    )

    assert portfolio.assets == assets
    assert portfolio.cost == 122


def test_invalid_portfolio():
    with pytest.raises(ValueError):
        Portfolio(assets=[], cost=122)

    with pytest.raises(ValueError):
        Portfolio(assets=["test", "test1"], cost=122)  # type: ignore


def test_valid_pricealert():
    asset = Asset(symbol="AST", name="Asset", count=100)

    pricealert = PriceAlert(asset=asset, target=10, direction="<")

    assert pricealert.asset == asset
    assert pricealert.target == 10
    assert pricealert.direction == "<"


def test_invalid_pricealert():
    with pytest.raises(ValueError):
        PriceAlert(asset="test", target=10, direction="<")  # type: ignore

    with pytest.raises(ValueError):
        PriceAlert(asset=Asset(symbol="AST", name="Asset", count=100), target=10, direction=10)  # type: ignore
