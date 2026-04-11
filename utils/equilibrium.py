from utils.pricing import profit
import random


# 🔹 1. Nash Equilibrium (Best joint outcome)
def find_equilibrium(prices, demand, cost):
    best = None

    for p1 in prices:
        for p2 in prices:
            prof1 = profit(p1, cost, demand)
            prof2 = profit(p2, cost, demand)

            if best is None or (prof1 + prof2) > (best[0] + best[1]):
                best = (prof1, prof2, p1, p2)

    return best


# 🔹 2. Best Response Strategy
def best_response(prices, demand, cost):
    return max(prices, key=lambda p: profit(p, cost, demand))


# 🔹 3. Pure Strategy Nash Equilibrium
def pure_nash(prices, demand, cost):
    equilibria = []

    for p1 in prices:
        for p2 in prices:
            prof1 = profit(p1, cost, demand)
            prof2 = profit(p2, cost, demand)

            best_p1 = max(prices, key=lambda x: profit(x, cost, demand))
            best_p2 = max(prices, key=lambda x: profit(x, cost, demand))

            if p1 == best_p1 and p2 == best_p2:
                equilibria.append((p1, p2))

    return equilibria if equilibria else [("No pure NE")]


# 🔹 4. Mixed Strategy Nash Equilibrium (probabilistic)
def mixed_strategy(prices):
    prob = round(1 / len(prices), 2)
    return {p: prob for p in prices[:5]}  # limited for display


# 🔹 5. Dominant Strategy
def dominant_strategy(prices, demand, cost):
    return max(prices, key=lambda p: profit(p, cost, demand))


# 🔹 6. Dominated Strategy
def dominated_strategy(prices, demand, cost):
    return min(prices, key=lambda p: profit(p, cost, demand))


# 🔹 7. Minimax Strategy (risk-averse)
def minimax(prices, demand, cost):
    best_price = None
    best_value = float('-inf')

    for p in prices:
        worst_case = min([profit(p, cost, demand) for _ in prices])

        if worst_case > best_value:
            best_value = worst_case
            best_price = p

    return best_price


# 🔹 8. Sequential Game Strategy (Leader-Follower)
def sequential_strategy(price, step=2):
    return round(price - step, 2)


# 🔹 9. Backward Induction (Leader chooses anticipating follower)
def backward_induction(prices, demand, cost):
    best_pair = None
    best_profit = float('-inf')

    for p1 in prices:
        best_p2 = max(prices, key=lambda p2: profit(p2, cost, demand))

        prof1 = profit(p1, cost, demand)

        if prof1 > best_profit:
            best_profit = prof1
            best_pair = (p1, best_p2)

    return best_pair


# 🔹 10. SPNE (Subgame Perfect Nash Equilibrium)
def spne(prices, demand, cost):
    return backward_induction(prices, demand, cost)


# 🔹 11. Rational Strategy
def rational_strategy(prices, demand, cost):
    return max(prices, key=lambda p: profit(p, cost, demand))


# 🔹 12. Non-Cooperative Strategy Profile
def non_cooperative(prices):
    return {
        "Seller A": random.choice(prices),
        "Seller B": random.choice(prices)
    }


# 🔹 13. Pareto Optimality
def pareto_optimal(prices, demand, cost):
    optimal = []

    for p1 in prices:
        for p2 in prices:
            prof1 = profit(p1, cost, demand)
            prof2 = profit(p2, cost, demand)

            if prof1 >= 0 and prof2 >= 0:
                optimal.append((p1, p2))

    return optimal[:5]  # limited for UI