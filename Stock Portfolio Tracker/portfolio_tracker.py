"""Calculate the value of a stock portfolio from a fixed price list."""

from decimal import Decimal, InvalidOperation

STOCK_PRICES = {
    "AAPL": Decimal("210.50"),
    "AMZN": Decimal("225.25"),
    "GOOGL": Decimal("180.75"),
    "MSFT": Decimal("465.00"),
    "NVDA": Decimal("170.25"),
    "TSLA": Decimal("320.00"),
}


def read_quantity(symbol: str) -> Decimal:
    while True:
        try:
            quantity = Decimal(input(f"Number of {symbol} shares: ").strip())
            if quantity > 0:
                return quantity
        except InvalidOperation:
            pass
        print("Enter a positive number (whole or fractional shares are allowed).")


def main() -> None:
    print("Available stocks:")
    print(", ".join(f"{symbol} (${price:.2f})" for symbol, price in STOCK_PRICES.items()))
    holdings: dict[str, Decimal] = {}

    while True:
        symbol = input("\nStock symbol (or 'done'): ").upper().strip()
        if symbol == "DONE":
            break
        if symbol not in STOCK_PRICES:
            print("That symbol is not in the available price list.")
            continue
        holdings[symbol] = holdings.get(symbol, Decimal("0")) + read_quantity(symbol)

    if not holdings:
        print("No holdings entered.")
        return

    total = Decimal("0")
    print("\nPortfolio summary")
    print("-" * 50)
    for symbol, quantity in holdings.items():
        value = quantity * STOCK_PRICES[symbol]
        total += value
        print(f"{symbol:<6} {quantity:>10} shares  x ${STOCK_PRICES[symbol]:>8.2f} = ${value:>10.2f}")
    print("-" * 50)
    print(f"Total portfolio value: ${total:.2f}")


if __name__ == "__main__":
    main()
