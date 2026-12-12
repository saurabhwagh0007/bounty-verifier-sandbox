def calculate_payout(amount: float, fee_percent: float = 5.0) -> float:
    """Calculate contributor payout after platform fee."""
    if amount <= 0:
        raise ValueError("Bounty amount must be positive")
    fee = amount * (fee_percent / 100.0)
    return round(amount - fee, 2)


def validate_claim(pr_merged: bool, checks_passed: bool) -> bool:
    """Verify whether a contributor is eligible to claim a bounty."""
    return pr_merged and checks_passed
