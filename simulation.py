import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# --- 1. CONFIGURATION ---
config = {
    "insider_threat_prob": 0.03,    # 3% chance (rogue employee)
    "cyber_attack_prob": 0.05,      # 5% chance (state actor)
    "physical_breach_prob": 0.01,   # 1% chance (break-in)
    "years_to_simulate": 10,
    "num_simulations": 10000
}

# --- 2. ENGINE ---
def run_simulation(cfg):
    years_stolen = []
    
    # Calculate combined yearly risk (Probability of at least one failing)
    # P(Fail) = 1 - P(All Safe)
    yearly_failure_prob = 1 - (
        (1 - cfg["insider_threat_prob"]) * (1 - cfg["cyber_attack_prob"]) * (1 - cfg["physical_breach_prob"])
    )
    
    print(f"Calculated Yearly Failure Rate: {yearly_failure_prob*100:.2f}%")

    for _ in range(cfg["num_simulations"]):
        stolen_year = -1
        for year in range(1, cfg["years_to_simulate"] + 1):
            if np.random.rand() < yearly_failure_prob:
                stolen_year = year
                break
        years_stolen.append(stolen_year)
        
    return years_stolen

# --- 3. RUN ---
print("Running Monte Carlo Simulation...")
data = run_simulation(config)

# --- 4. VISUALIZATION ---
# Filter out successful defenses (where year is -1)
failures = [x for x in data if x != -1]
failures.sort()

# Calculate Cumulative Percentage
counts, bin_edges = np.histogram(failures, bins=range(1, config["years_to_simulate"] + 2))
cdf = np.cumsum(counts) / config["num_simulations"] * 100

# Plotting
plt.figure(figsize=(10, 6))
sns.set_theme(style="darkgrid")

# Draw the line
plt.plot(range(1, config["years_to_simulate"] + 1), cdf, marker='o', color='crimson', linewidth=3)
plt.fill_between(range(1, config["years_to_simulate"] + 1), cdf, color='crimson', alpha=0.3)

# Labels
plt.title(f"Cumulative Probability of Model Exfiltration ({config['years_to_simulate']} Year Horizon)", fontsize=16, fontweight='bold')
plt.xlabel("Years from Deployment", fontsize=12)
plt.ylabel("Probability of Theft (%)", fontsize=12)
plt.ylim(0, 100)
plt.xticks(range(1, config["years_to_simulate"] + 1))

# Add text annotation for the final risk
final_risk = cdf[-1]
plt.text(config["years_to_simulate"], final_risk + 2, f"{final_risk:.1f}% Risk", 
         ha='center', color='darkred', fontweight='bold', fontsize=12)

# Save and Show
plt.savefig("exfiltration_risk_curve.png")
print(f"✅ Graph saved as 'exfiltration_risk_curve.png'")
plt.show()