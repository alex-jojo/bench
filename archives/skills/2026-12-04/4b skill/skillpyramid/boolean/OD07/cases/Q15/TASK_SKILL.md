# Promotion Selection Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion based on order conditions evaluated in sequence.

## Possible Strategies
1. Check if the order is a first order (a). If true, apply the corresponding promotion.
2. If not, check if the customer is a member (b) and the order was placed via the app (c). If both are true, apply the corresponding promotion.
3. If not, check if the subtotal is ≥200 (d), the order includes a store-brand item (e), and the order was placed on Saturday (f). If all are true, apply the corresponding promotion.
4. If none of the above conditions are met, apply "No promotion".

## Retrieved Lessons
- If the order includes a store-brand item (e) and was placed on Saturday (f), apply "CNY 20 off".
- If the order was placed via the app (c) and the subtotal is ≥200 (d), apply "CNY 20 off".
- If the order was placed on Saturday (f), apply "Free shipping".

## Execution Checklist
- Check if the order is a first order (a). If true, apply the promotion.
- If not, check if the customer is a member (b) and the order was placed via the app (c). If both are true, apply the promotion.
- If not, check if the subtotal is ≥200 (d), the order includes a store-brand item (e), and the order was placed on Saturday (f). If all are true, apply the promotion.
- If none of the above conditions are met, apply "No promotion".

## Cautions
- Conditions must be evaluated in strict order. Do not skip or reorder conditions.
- Ensure all six facts (a-f) are used exactly once across the three conditions.
- Environment feedback always overrides the skill's recommendations.