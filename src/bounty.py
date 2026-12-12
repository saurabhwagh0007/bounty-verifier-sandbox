def calculate_payout(
    amount: float, fee_percent: float = 5.0, exchange_rate: float = 1.0
) -> float:
    """Calculate contributor payout after platform fee and optional exchange rate."""
    if amount <= 0:
        raise ValueError("Bounty amount must be positive")
    if not (0 <= fee_percent <= 50):
        raise ValueError("Fee percent must be between 0 and 50")
    if exchange_rate <= 0:
        raise ValueError("Exchange rate must be positive")
    fee = amount * (fee_percent / 100.0)
    return round((amount - fee) * exchange_rate, 2)


def validate_claim(pr_merged: bool, checks_passed: bool) -> bool:
    """Verify whether a contributor is eligible to claim a bounty."""
    return pr_merged and checks_passed
