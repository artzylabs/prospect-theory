# Prospect Theory — Week 1 Build  

This project is exploring human decision-making through the **Prospect Theory value function** (Kahneman & Tversky) with **loss aversion** and curvature for gains and losses.  

## Why  
Kahneman’s *Thinking, Fast and Slow* showed how **System 1** (fast, emotional) distorts value:  
- Concave for gains → *risk-averse when winning*.  
- Convex for losses → *risk-seeking when losing*.  
- Losses loom larger than gains → *loss aversion (λ ≈ 2)*.  

This repo translates those biases into a **function you can run, test, and visualize**.  

## Prospect Theory Function  
\[
v(x) =
\begin{cases}
x^{\alpha}, & x \geq 0 \\
-\lambda(-x)^{\beta}, & x < 0
\end{cases}
\]  

- **α** → curvature for gains (risk aversion).  
- **β** → curvature for losses (risk-seeking).  
- **λ** → loss aversion (losses hurt more than gains feel good).  

## Behavioral Profiles (example parameters)  

| Profile            | α (gains) | β (losses) | λ (loss aversion) | Behavior signature |
|--------------------|-----------|------------|-------------------|--------------------|
| **Typical human**  | 0.88      | 0.88       | 2.0               | Risk-averse in gains, risk-seeking in losses, avoids fair bets. |
| **Gambler**        | 1.0       | 0.5        | 1.0               | Overweights small gains, chases losses, low sensitivity to loss. |
| **Pro investor**   | 0.95–1.0  | 0.95–1.0   | 1.3–1.5           | Almost linear, disciplined risk management, cuts losers. |
| **“Poor man” mind**| 0.65      | 0.65       | 3.0               | Fear of losses, cashes out too early, clings to losers, buys lottery tickets. |

## Install  
```bash
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```  

## Run the demo plot  
```bash
python -m examples.plot_value
```  

## Run tests  
```bash
pytest -q
```  
