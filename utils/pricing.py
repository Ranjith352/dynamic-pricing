import numpy as np

# 🔹 Profit Function
def profit(price, cost, demand):
    return (price - cost) * demand


# 🔹 AI Competitor Pricing (basic)
def ai_price(price):
    return price * 0.95


# 🔥 1. Dynamic Demand Model
def dynamic_demand(base_demand, price, sensitivity=0.5):
    demand = base_demand - sensitivity * price
    return max(1, demand)  # demand should not go below 1


# 🔹 Optimal Price (Profit Maximization)
def optimal_price(price_range, cost, demand):
    best_price = max(price_range, key=lambda p: profit(p, cost, demand))
    return best_price


# 🔹 Profit Maximization with Value
def maximize_profit(price_range, cost, demand):
    profits = [(p, profit(p, cost, demand)) for p in price_range]
    best = max(profits, key=lambda x: x[1])
    return {
        "price": best[0],
        "profit": best[1]
    }


# 🔹 Best Response Function
def best_response_price(price_range, competitor_price, cost, demand):
    return max(price_range, key=lambda p: profit(p, cost, demand))


# 🔹 Break-even Price
def break_even_price(cost):
    return cost


# 🔹 Risk Evaluation
def risk_level(profit_a, profit_b):
    if profit_a < 0 or profit_b < 0:
        return "High Risk"
    elif profit_a < 100 or profit_b < 100:
        return "Medium Risk"
    else:
        return "Low Risk"


# 🔹 Pricing Strategy Classification
def strategy_type(price, cost):
    margin = price - cost

    if margin < 1:
        return "Aggressive Pricing"
    elif margin < 5:
        return "Competitive Pricing"
    else:
        return "Premium Pricing"


# 🔹 Competitive Advantage
def competitive_advantage(price_a, price_b):
    if price_a < price_b:
        return "Seller A has price advantage"
    elif price_b < price_a:
        return "Seller B has price advantage"
    else:
        return "Both sellers are equally competitive"


# 🔹 Demand Sensitivity
def demand_sensitivity(price, demand):
    return demand / (price + 1)


# 🔹 Revenue Function
def revenue(price, demand):
    return price * demand


# 🔥 3. Multi-Competitor Model
def multi_competitor_prices(base_price):
    return [
        round(base_price * 0.95, 2),
        round(base_price * 1.05, 2),
        round(base_price * 1.10, 2)
    ]


# 🔥 4. Strategy Comparison
def strategy_comparison(price_range, cost, demand):
    strategies = {
        "Aggressive": min(price_range),
        "Balanced": sum(price_range) // len(price_range),
        "Premium": max(price_range)
    }

    result = {}
    for name, price in strategies.items():
        result[name] = round(profit(price, cost, demand), 2)

    return result


# 🔥 5. Profit Heatmap (Payoff Matrix)
def profit_matrix(price_range, cost, demand):
    matrix = []
    for p1 in price_range:
        row = []
        for p2 in price_range:
            val = profit(p1, cost, demand)
            row.append(round(val, 2))
        matrix.append(row)
    return matrix


# 🔥 6. Time-Based Pricing Strategy
def time_based_pricing(initial_price, rounds=5):
    prices = []
    price = initial_price

    for i in range(rounds):
        price = price * 0.97  # gradual decrease
        prices.append(round(price, 2))

    return prices


# 🔥 7. Learning Competitor Model
def learning_competitor(price, round_no):
    return round(price * (1 - 0.02 * round_no), 2)


# 🔥 8. Recommendation Score
def recommendation_score(profit):
    if profit < 0:
        return 30
    elif profit < 100:
        return 60
    elif profit < 500:
        return 80
    else:
        return 95


# 🔥 10. What-if Analysis
def what_if_analysis(price, cost, demand, change=2):
    new_price = price + change
    new_profit = profit(new_price, cost, demand)

    return {
        "new_price": round(new_price, 2),
        "new_profit": round(new_profit, 2)
    }