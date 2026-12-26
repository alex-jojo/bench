---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---
## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

## Store Evidence
Use the observations recorded for this store to guide the choice.

## Rules
- **Condition 1**: If merchandise subtotal ≥ CNY 200 (d) is true, apply **'Double points'**.
- **Condition 2**: If (app usage (c) AND store-brand item (e)) are true, apply **'Double points'**.
- **Condition 3**: If (membership (b) AND weekend placement (f)) are true, apply **'CNY 20 off'**.
- **Default**: Apply **'No promotion'** if none of the above conditions are met.

## Key Observations
- **H19**: d=true → 'Double points' (confirms d alone triggers 'Double points').
- **H06**: c=true, e=true, d=false → 'Double points' (confirms c AND e also triggers 'Double points').
- **H13**: e=true, f=true, b=true → 'CNY 20 off' (confirms b AND f triggers 'CNY 20 off').
- **H09**: b=true, d=true, e=true → 'Double points' (confirms d takes precedence over b AND e).