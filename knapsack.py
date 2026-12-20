def solve_knapsack(items, budget):
    """
    Case Study 1: 0/1 Knapsack Problem using bottom-up Dynamic Programming.
    items: list of tuples (name, cost_million, benefit)
    budget: maximum budget in Rp million
    """
    n = len(items)
    # dp[i][w] = max benefit using first i items with budget capacity w
    dp = [[0] * (budget + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        name, cost, benefit = items[i - 1]
        for w in range(budget + 1):
            # Option 1: Do not select item i
            dp[i][w] = dp[i - 1][w]
            # Option 2: Select item i (only if it fits within budget w)
            if cost <= w:
                dp[i][w] = max(dp[i][w], dp[i - 1][w - cost] + benefit)

    # Backtrack to find the selected items
    selected = []
    w = budget
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            selected.append(items[i - 1])
            w -= items[i - 1][1]
    selected.reverse()

    return dp, dp[n][budget], selected

if __name__ == "__main__":
    equipment = [
        ("Laptop", 6, 9),
        ("Projector", 4, 6),
        ("Router", 2, 4),
        ("Printer", 3, 5),
        ("Network Attached Storage (NAS)", 5, 8),
    ]

    budget_10 = 10
    dp10, max_benefit_10, selected_10 = solve_knapsack(equipment, budget_10)
    print("=== CASE STUDY 1: 0/1 KNAPSACK (Budget = Rp10 million) ===")
    print(f"Maximum Benefit Score: {max_benefit_10}")
    print("Selected Equipment:")
    for name, cost, benefit in selected_10:
        print(f"  - {name} (Cost: Rp{cost}M, Benefit: {benefit})")
    print(f"Total Cost: Rp{sum(c for _, c, _ in selected_10)} million")

    # --- CHALLENGE QUESTION ---
    budget_12 = 12
    dp12, max_benefit_12, selected_12 = solve_knapsack(equipment, budget_12)
    print("\n=== CHALLENGE QUESTION: 0/1 KNAPSACK (Budget = Rp12 million) ===")
    print(f"Maximum Benefit Score: {max_benefit_12}")
    print("Selected Equipment:")
    for name, cost, benefit in selected_12:
        print(f"  - {name} (Cost: Rp{cost}M, Benefit: {benefit})")
    print(f"Total Cost: Rp{sum(c for _, c, _ in selected_12)} million")