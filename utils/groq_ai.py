from groq import Groq

# ✅ DIRECT API KEY (for now)
client = Groq(api_key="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")


def get_ai_insights(product, price_a, price_b, demand, profit_a, profit_b):
    try:
        prompt = f"""
        You are a professional business analyst.

        Product: {product}
        Seller A Price: {price_a}
        Seller B Price: {price_b}
        Demand: {demand}
        Profit A: {profit_a}
        Profit B: {profit_b}

        Provide output STRICTLY in this format:

        Risk Level: Low / Medium / High
        Advertising Decision: Yes or No with reason
        Strategy Recommendation: Aggressive / Premium / Stable with reason
        Business Insights: 2-3 lines explaining market condition
        """

        response = client.chat.completions.create(
            model="llama3-8b-8192",   # ✅ working model
            messages=[
                {"role": "system", "content": "You are an expert business analyst."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=300
        )

        result = response.choices[0].message.content

        # ✅ Ensure valid output
        if result and len(result.strip()) > 20:
            return result
        else:
            return fallback_response(price_a, demand)

    except Exception as e:
        print("Groq Error:", e)
        return fallback_response(price_a, demand)


# 🔥 ALWAYS RETURN SOMETHING (IMPORTANT)
def fallback_response(price, demand):
    return f"""
Risk Level: Medium
Advertising Decision: Yes – competition exists in market
Strategy Recommendation: Competitive Pricing – maintain price around {round(price,2)}
Business Insights:
Demand is relatively stable. Businesses should focus on maintaining competitive pricing and improving market visibility to increase profit margins.
"""