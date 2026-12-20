def solve_coin_change(target, coins):
    """
    Case Study 2: Minimum Coin Change using bottom-up Dynamic Programming.
    target: target amount (in thousands of rupiah)
    coins: list of available coin denominations (in thousands of rupiah)
    """
    INF = float("inf")
    dp = [INF] * (target + 1)
    parent = [-1] * (target + 1)  # tracks which coin gave the optimal answer
    dp[0] = 0

    for x in range(1, target + 1):
        for coin in coins:
            if coin <= x and dp[x - coin] + 1 < dp[x]:
                dp[x] = dp[x - coin] + 1
                parent[x] = coin

    # Backtrack to reconstruct the chosen coin combination
    selected_coins = []
    curr = target
    while curr > 0:
        selected_coins.append(parent[curr])
        curr -= parent[curr]

    return dp, parent, dp[target], selected_coins

# --- CASE STUDY 2 ---
if __name__ == "__main__":

    target_amount = 6  # Rp6,000 expressed in thousands
    coin_denominations = [1, 3, 4]  # Rp1,000, Rp3,000, Rp4,000
    dp_coin, parent, min_coins, chosen_coins = solve_coin_change(
        target_amount, coin_denominations
    )
    print("\n=== CASE STUDY 2: MINIMUM COIN CHANGE (Target = Rp6,000) ===")
    print(f"DP Table (0..6 in thousands): {dp_coin}")
    print(f"Minimum Number of Coins: {min_coins}")
    print("Selected Denominations:", [f"Rp{c * 1000:,}" for c in chosen_coins])
