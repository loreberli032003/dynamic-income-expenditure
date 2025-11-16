\# Dynamic Income–Expenditure Model (Cobweb Diagram)

This project implements a simple dynamic \*\*income–expenditure model\*\* in Python,

based on the Keynesian cross with adaptive adjustment:

\[

Y\_{t+1} = Y\_t + \phi \big( Z(Y\_t) - Y\_t \big), \quad Z(Y) = A + \epsilon Y

\]

where:

- \( Y\_t \): income/production at time t
- \( Z(Y\_t) \): aggregate demand
- \( A \): autonomous demand
- \( \epsilon \): marginal propensity to spend
- \( \phi \): speed of adjustment

The script plots:

1. The \*\*aggregate demand curve\*\* \( Z(Y) \) and the \*\*45-degree line\*\* \( Y = Z \),

together with the \*\*cobweb path\*\* of the economy.

1. The \*\*time path of income\*\* \( Y\_t \) over the simulation horizon.

This code was written for a course in \*\*Computational Economics / Macroeconomics\*\*.

\---

\## How to run

\```bash

pip install -r requirements.txt

python income\_expenditure.py
