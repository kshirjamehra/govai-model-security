# Probabilistic Modeling of Model Weight Exfiltration Risks

![Status](https://img.shields.io/badge/Status-Research%20Prototype-blue)
![Focus](https://img.shields.io/badge/Focus-Information%20Security%20%26%20Containment-red)
![Python](https://img.shields.io/badge/Python-3.10%2B-green)

## 📖 Abstract & Motivation

As AI labs develop "Superalignment" techniques for future AGI models, a critical assumption is that the model weights can be kept secure from state actors or rogue groups. This repository challenges that assumption by modeling **Model Containment** not as a binary state ("Safe" vs. "Stolen"), but as a decaying probability function over time.

Using **Monte Carlo simulations**, this project quantifies the "Cumulative Risk of Exfiltration" over a 10-year strategic horizon, demonstrating how minor annual vulnerabilities compound into near-certainty of theft.

---

## 🛠️ Methodology: Stochastic Risk Modeling

### 🎯 Research Context
Standard security policies often focus on "Active Defense" (firewalls, air-gapping). However, empirical InfoSec data suggests that risk accumulation is stochastic. Even high-security facilities face non-zero probabilities of failure due to **Insider Threats** (Snowden-style leaks) or **Advanced Persistent Threats (APTs)**.

### 🧮 The Mathematical Model
The simulation aggregates independent risk vectors into a unified **Yearly Failure Probability ($P_{fail}$)** and projects this over a timeline $T$.

The probability of maintaining containment for a single year is defined as:

$$P_{safe\_year} = (1 - P_{insider}) \times (1 - P_{cyber}) \times (1 - P_{physical})$$

Where our base assumptions (derived from industry actuarial data) are:
* $P_{insider} = 0.03$ (3% risk of rogue employee)
* $P_{cyber} = 0.05$ (5% risk of state-actor breach)
* $P_{physical} = 0.01$ (1% risk of physical site compromise)

The **Cumulative Probability of Exfiltration** after $Y$ years is therefore:

$$P_{exfiltration}(Y) = 1 - (P_{safe\_year})^Y$$

The Monte Carlo engine runs this probabilistic scenario **10,000 times** to account for variance and edge cases.

---

## 📊 Visual Output

### Figure 1: The Containment Decay Curve
*The graph below illustrates the "Inevitability of Leakage." Despite a 92% annual success rate, the likelihood of a leak exceeds 50% within the 7-year mark.*

![Cumulative Exfiltration Risk Curve](exfiltration_risk_curve.png)

### Key Findings
1.  **The "Time" Factor:**
    * While the lab is statistically likely to be safe in Year 1 (~8% risk), the cumulative risk crosses the **Critical Threshold (>50%)** by Year 7.
    * **Conclusion:** Time is the primary adversary. Long-term containment of superintelligent weights is mathematically improbable without changing the security paradigm.
2.  **Policy Implication:**
    * Reliance on "Perimeter Defense" is insufficient.
    * **Recommendation:** Governance frameworks must enforce **"Post-Exfiltration Mitigation"** strategies (e.g., Hardware-locked weights, Remote Kill-Switches, or "Poisoned" weights that require a daily cryptographic key to function).

---

## 🚀 Installation & Usage

### Prerequisites
* Python 3.10+
* `numpy` (for stochastic generation)
* `matplotlib` / `seaborn` (for statistical visualization)

### Setup
1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/YOUR_USERNAME/govai-model-security.git](https://github.com/YOUR_USERNAME/govai-model-security.git)
    ```
2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
3.  **Run the Monte Carlo Simulation:**
    ```bash
    python simulation.py
    ```
4.  **View Results:**
    The script outputs the raw probability stats to the terminal and generates the `exfiltration_risk_curve.png` visualization.

---
*Author: [Kshirja Mehra] | AI Governance & Security Research Portfolio*