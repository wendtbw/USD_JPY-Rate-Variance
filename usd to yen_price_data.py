class Colors:
    GREEN = "\033[92m"
    RED = "\033[91m"
    YELLOW = "\033[93m"
    RESET = "\033[0m"


def read_positive_float(prompt: str) -> float:
    """Prompt until the user enters a valid positive number."""
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                raise ValueError
            return value
        except ValueError:
            print("Please enter a valid positive number.")


def format_yen(amount: float) -> str:
    return f"¥{round(amount):,}"


def main() -> None:
    current_rate = read_positive_float(
        "Please enter the current USD/JPY rate: "
    )
    funds = read_positive_float(
        "Please enter the amount of funds in USD: "
    )

    print()

    base_amount = funds * current_rate
    for variance in range(4, 0, -1):
        rate = current_rate + variance
        converted = funds * rate
        difference = converted - base_amount
        print(
            f"At {rate:.2f}: {format_yen(converted)} "
            f"{Colors.GREEN}(+{format_yen(difference)}) JPY{Colors.RESET}"
        )


    print(
        f"{Colors.YELLOW}Base: {current_rate:.2f} USD/JPY — "
        f"${funds:,.2f} converts to {format_yen(base_amount)} JPY"
        f"{Colors.RESET}"
    )


    for variance in range(1, 5):
        rate = current_rate - variance
        converted = funds * rate
        difference = converted - base_amount
        print(
            f"At {rate:.2f}: {format_yen(converted)} "
            f"{Colors.RED}({format_yen(difference)}) JPY{Colors.RESET}"
        )


if __name__ == "__main__":
    main()
