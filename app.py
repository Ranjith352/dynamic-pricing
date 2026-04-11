from flask import Flask, render_template, request
import plotly.graph_objs as go

# 🔹 PDF
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

# 🔹 Game Theory
from utils.equilibrium import (
    find_equilibrium, best_response, pure_nash, mixed_strategy,
    dominant_strategy, dominated_strategy, minimax,
    backward_induction, spne, rational_strategy,
    sequential_strategy, non_cooperative, pareto_optimal
)

# 🔹 Data + Pricing
from utils.data_loader import load_data, get_products
from utils.pricing import *

from utils.groq_ai import get_ai_insights

app = Flask(__name__)

# 🔥 LOAD DATA SAFELY
try:
    df = load_data()
    products = get_products(df)
    print("✅ Dataset Loaded Successfully")
    print(products.head())
except Exception as e:
    print("❌ Dataset Error:", e)
    products = None

last_result = {}


# 🔹 Safe AI
def safe_ai_call(*args):
    try:
        result = get_ai_insights(*args)
        return result if result else None
    except Exception as e:
        print("AI Error:", e)
        return None


# 🔹 Home
@app.route('/')
def home():
    return render_template('index.html')


# 🔥 MAIN ROUTE
@app.route('/simulate', methods=['GET', 'POST'])
def simulate():
    global last_result

    # 🔥 HANDLE EMPTY DATASET
    if products is None or products.empty:
        return render_template(
            'simulate.html',
            products=[],
            error="Dataset not loaded properly. Check CSV file."
        )

    if request.method == 'POST':

        try:
            product = request.form.get('product')
            cost_input = request.form.get('cost')
            mode = request.form.get('mode')

            if not product:
                raise Exception("Please select a product")

            if not cost_input:
                raise Exception("Cost is required")

            cost = float(cost_input)

            # 🔥 SAFE PRODUCT FETCH
            row = products[products['Description'] == product]

            if row.empty:
                raise Exception("Selected product not found")

            row = row.iloc[0]

            base_demand = float(row['Quantity'])
            market_price = float(row['UnitPrice'])

            price_range = list(range(1, 50))

            # 🔥 Demand
            demand = dynamic_demand(base_demand, market_price)

            # 🔥 Pricing
            price_a = optimal_price(price_range, cost, demand)
            price_b = learning_competitor(price_a, 2) if mode == "ai" else market_price * 1.1

            profit_a = profit(price_a, cost, demand)
            profit_b = profit(price_b, cost, demand)

            # 🔥 Strategy
            risk = risk_level(profit_a, profit_b)
            strategy = strategy_type(price_a, cost)
            advantage = competitive_advantage(price_a, price_b)

            # 🔥 Advanced
            competitors = multi_competitor_prices(price_a)
            strategy_table = strategy_comparison(price_range, cost, demand)

            heatmap = go.Figure(
                data=go.Heatmap(z=profit_matrix(price_range[:20], cost, demand))
            ).to_html(False)

            time_prices = time_based_pricing(price_a)
            score = recommendation_score(profit_a)
            what_if = what_if_analysis(price_a, cost, demand)

            graph = go.Figure([
                go.Scatter(
                    x=price_range,
                    y=[profit(p, cost, demand) for p in price_range]
                )
            ]).to_html(False)

            # 🔥 Game Theory
            eq = find_equilibrium(price_range, demand, cost)

            best_resp = best_response(price_range, demand, cost)
            pure_eq = pure_nash(price_range, demand, cost)
            mixed_eq = mixed_strategy(price_range)

            dom = dominant_strategy(price_range, demand, cost)
            dominated = dominated_strategy(price_range, demand, cost)

            mini = minimax(price_range, demand, cost)

            seq = sequential_strategy(price_a)
            bi = backward_induction(price_range, demand, cost)
            spne_val = spne(price_range, demand, cost)

            rational = rational_strategy(price_range, demand, cost)
            noncoop = non_cooperative(price_range)

            pareto = pareto_optimal(price_range, demand, cost)

            # 🔥 PAYOFF MATRIX
            matrix_prices = list(range(5, 15))
            payoff_matrix = [
                [
                    (round(profit(p1, cost, demand), 1),
                     round(profit(p2, cost, demand), 1))
                    for p2 in matrix_prices
                ]
                for p1 in matrix_prices
            ]

            # 🔥 GAME TREE
            game_tree = {
                "Seller A Options": matrix_prices[:5],
                "Seller B Best Response": best_response(matrix_prices, demand, cost)
            }

            # 🤖 AI
            ai_text = safe_ai_call(product, price_a, price_b, demand, profit_a, profit_b)
            ai = {"insights": ai_text or "AI unavailable"}

            # 🔥 SAVE FOR PDF
            last_result = {
                "product": product,
                "price_a": price_a,
                "price_b": price_b,
                "profit_a": profit_a,
                "profit_b": profit_b,
                "risk": risk,
                "strategy": strategy,
                "score": score,
                "ai": ai["insights"]
            }

            return render_template(
                'result.html',
                product=product,
                price_a=round(price_a, 2),
                price_b=round(price_b, 2),
                profit_a=round(profit_a, 2),
                profit_b=round(profit_b, 2),

                graph=graph,
                heatmap=heatmap,
                eq=eq,

                optimal=price_a,
                max_profit_data={"profit": profit_a},

                risk=risk,
                strategy=strategy,
                advantage=advantage,

                competitors=competitors,
                strategy_table=strategy_table,
                time_prices=time_prices,
                score=score,
                what_if=what_if,

                best_resp=best_resp,
                pure_eq=pure_eq,
                mixed_eq=mixed_eq,
                dom=dom,
                dominated=dominated,
                mini=mini,
                seq=seq,
                bi=bi,
                spne=spne_val,
                rational=rational,
                noncoop=noncoop,
                pareto=pareto,

                payoff_matrix=payoff_matrix,
                matrix_prices=matrix_prices,
                game_tree=game_tree,

                ai=ai
            )

        except Exception as e:
            return render_template(
                'simulate.html',
                products=products['Description'].tolist() if not products.empty else [],
                error=str(e)
            )

    return render_template(
        'simulate.html',
        products=products['Description'].tolist() if not products.empty else [],
        error=None
    )


# 🔥 ANALYTICS
@app.route('/analytics')
def analytics():

    if products is None or products.empty:
        return render_template(
            'analytics.html',
            error="Dataset not loaded"
        )

    prices = products['UnitPrice']
    demand = products['Quantity']

    fig1 = go.Figure([go.Scatter(x=prices, y=demand, mode='markers')])
    fig2 = go.Figure([go.Histogram(x=prices)])
    fig3 = go.Figure([go.Histogram(x=demand)])
    fig4 = go.Figure([go.Scatter(x=prices, y=prices * demand, mode='markers')])

    return render_template(
        'analytics.html',
        graph1=fig1.to_html(False),
        graph2=fig2.to_html(False),
        graph3=fig3.to_html(False),
        graph4=fig4.to_html(False),
        avg_price=round(prices.mean(), 2),
        avg_demand=round(demand.mean(), 2),
        total_products=len(products),
        ai_summary="Insights based on dataset"
    )


# 🔥 PDF
@app.route('/download_report')
def download_report():

    doc = SimpleDocTemplate("pricing_report.pdf")
    styles = getSampleStyleSheet()

    content = []
    content.append(Paragraph("📊 Pricing Decision Report", styles['Title']))
    content.append(Spacer(1, 10))

    if last_result:
        for key, value in last_result.items():
            content.append(Paragraph(f"{key}: {value}", styles['Normal']))
    else:
        content.append(Paragraph("No data available", styles['Normal']))

    doc.build(content)

    return "✅ Report generated successfully!"


# 🔹 ERROR
@app.errorhandler(500)
def internal_error(error):
    return render_template(
        'simulate.html',
        products=[],
        error="Something went wrong"
    ), 500


if __name__ == '__main__':
    app.run(debug=True)