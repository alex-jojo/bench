# Determine Promotion Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on the order's attributes and the first true condition.

## Possible Strategies
1. Check if the order includes a store-brand item (e) **and** was placed on Saturday (f) → "Double points".
2. If not, check if the subtotal is ≥ CNY 200 (d) **and** includes a store-brand item (e) → "CNY 20 off".
3. If not, check if the customer is a Member (b) **and** placed via the app (c) → "Double points".
4. If none of the above, apply "No promotion".

## Retrieved Lessons
- **OD-od11-h07**: Store-brand item (e) and Saturday (f) → "Double points".
- **OD-od11-h08**: Subtotal ≥ 200 (d) **and** store-brand item (e) → "CNY 20 off".
- **OD-od11-h18**: Member (b) **and** app (c) → "Double points".
- **OD-od11-h04**: Subtotal ≥ 200 (d) **and** store-brand item (e) → "CNY 20 off".

## Execution Checklist
- **Check Condition 1**: Is the order a store-brand item (e) **and** placed on Saturday (f)?  
  → Yes → Apply **"Double points"**.
- **Else Check Condition 2**: Is the subtotal ≥ CNY 200 (d) **and** includes a store-brand item (e)?  
  → No (subtotal is 86) → Proceed.
- **Else Check Condition 3**: Is the customer a Member (b) **and** placed via the app (c)?  
  → No (membership is "Regular customer") → Proceed.
- **Default**: Apply **"No promotion"**.

## Cautions
- Ensure conditions are evaluated in the correct order (1 → 2 → 3).
- Each fact (a-f) must be used exactly once across conditions.
- Environment feedback always overrides this skill.