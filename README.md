In today’s competitive e-commerce environment, pricing plays a crucial role in determining a company’s success. Businesses continuously adjust their prices based on customer demand, competitor strategies, and market conditions. This process, known as dynamic pricing, requires intelligent decision-making to maximize profit while remaining competitive.

This project focuses on modeling dynamic pricing using concepts from game theory. Game theory provides a mathematical framework to analyze strategic interactions between competing sellers. By integrating multiple strategies such as Nash Equilibrium, Minimax Strategy, and Pareto Optimality, this system simulates real-world pricing competition among sellers.

Unlike traditional models, this project uses real-world transactional data to estimate demand and profit, making the system more practical and realistic. The application is developed using Flask and provides an interactive interface for users to analyze pricing strategies, simulate competition, and make informed decisions.
Objectives
The main objectives of this project are:
•	To model dynamic pricing in an e-commerce environment 
•	To apply game theory strategies in competitive pricing scenarios 
•	To analyze the impat of pricing decisions on demand and profit 
•	To develop a web-based system for simulation and visualization 
•	To provide optimal pricing recommendations based on data 
System Overview
The system is designed as a web-based application that integrates data analytics with game theory concepts. It allows users to simulate pricing strategies, visualize trends, and evaluate outcomes under different competitive conditions.
The system consists of the following modules:
•	Game Engine – Handles demand and profit calculations using real dataset 
•	Strategy Engine – Implements game theory strategies 
•	Simulation Module – Performs multi-round pricing simulations 
•	Analytics Dashboard – Displays graphs and insights 
•	User Interaction Module – Accepts user input for pricing decisions 
Dataset Description
The project uses the Online Retail Dataset, which contains real transactional data from an e-commerce platform. The dataset includes attributes such as product price, quantity sold, and transaction time.
Key features used:
•	UnitPrice – Represents the product price 
•	Quantity – Indicates demand 
•	InvoiceDate – Used for time-based analysis 
The dataset is preprocessed to remove invalid entries such as negative prices and quantities. It is then used to derive a relationship between price and demand, which forms the foundation of the pricing model
Methodology
The methodology of the project involves combining data-driven modeling with game theory strategies.
1. Demand Modeling
Demand is estimated by analyzing historical data. For a given price, similar price points are identified, and the corresponding demand is calculated.
2. Profit Calculation
Profit is calculated using the formula:
Profit = (Price – Cost) × Demand
The model also considers competitor pricing, where demand increases if the price is lower than competitors and decreases otherwise.
3. Multi-Round Simulation
The system simulates multiple rounds of pricing decisions where prices evolve dynamically over time. This helps in understanding long-term strategy behavior.
Game Theory Strategies Implemented
The project incorporates multiple game theory strategies to analyze competitive behavior:
•	Pure Strategy Nash Equilibrium – Identifies stable strategy combinations 
•	Mixed Strategy Nash Equilibrium – Uses probability-based strategies 
•	Minimax Strategy – Minimizes maximum possible loss 
•	Best Response Strategy – Determines optimal response to competitor actions 
•	Dominant and Dominated Strategies – Identifies consistently better or worse strategies 
•	Pareto Optimality – Finds mutually beneficial outcomes 
•	Backward Induction – Solves sequential decision-making problems 
•	Subgame Perfect Nash Equilibrium (SPNE) – Ensures optimal decisions at every stage 
•	Sequential Strategy – Models repeated interactions 
•	Non-Cooperative Strategy Profiles – Represents independent decision-making 
•	Rational Strategy – Assumes profit-maximizing behavior 
These strategies are integrated into the system to provide comprehensive analysis of pricing decisions
Features of the System
1. Real-Time Graphs
The system provides graphical visualization of:
•	Price vs Demand 
•	Price vs Profit 
•	Profit over multiple rounds 
2. Multi-Round Simulation
Simulates dynamic pricing over several rounds to observe strategy evolution.
3. Strategy Comparison Engine
Compares different strategies based on:
•	Profit 
•	Risk 
•	Stability 
4. Optimal Pricing Recommendation
Suggests the best price that maximizes profit along with expected demand.
5. User Interaction
Users can input their price and competitor price to analyze outcomes.
Technologies Used
•	Frontend: HTML, CSS, Bootstrap, Chart.js 
•	Backend: Flask (Python) 
•	Data Processing: Pandas, NumPy 
•	Conceptual Framework: Game Theory 
Results and Analysis
The system demonstrates how different pricing strategies affect demand and profitability. The results show that:
•	Lower prices tend to increase demand but may reduce profit margins 
•	Higher prices increase profit per unit but reduce demand 
•	Optimal pricing balances both factors 
•	Game theory strategies help identify stable and optimal pricing decisions 
The graphical representation provides clear insights into pricing trends and strategic behavior.
Conclusion
This project successfully demonstrates the application of game theory in dynamic pricing for e-commerce. By combining real-world data with strategic decision-making models, the system provides meaningful insights into competitive pricing.
The integration of multiple strategies, simulation techniques, and visualization tools makes the system both practical and informative. It highlights the importance of data-driven decision-making in modern business environments.


