def get_contract_specs(symbol: str) -> dict:
    """
    Contract specifications for futures.
    Values based on CME specs.
    """
    specs = {
        "NQ": {
            "tick_size": 0.25,
            "multiplier": 20,   # $20 per point
            "exchange": "CME"
        },
        "MNQ": {
            "tick_size": 0.25,
            "multiplier": 2,    # $2 per point
            "exchange": "CME"
        }
    }

    if symbol not in specs:
        raise ValueError(f"Unknown contract symbol: {symbol}")

    return specs[symbol]
