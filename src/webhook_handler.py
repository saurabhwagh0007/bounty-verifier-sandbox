from src.bounty import calculate_payout, validate_claim


def process_merged_pr(amount: float, pr_merged: bool, checks_passed: bool) -> dict:
    """Process a merged pull request and compute final bounty disbursement."""
    if not validate_claim(pr_merged, checks_passed):
        return {"status": "ineligible", "payout": 0.0}
    payout = calculate_payout(amount)
    return {"status": "approved", "payout": payout}
