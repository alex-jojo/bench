# Determine Promotion Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion (Double points, CNY 20 off, Free shipping, or No promotion) based on order conditions, prioritizing higher-impact factors like first-time status and app usage.

## Possible Strategies
1. Check if the customer is a first-time order (a) and placed via the app (c). If both are true, apply **"Double points"**.
2. If not, check if the order includes a store-brand item (e) and was placed on Saturday (f). If both are true, apply **"CNY 20 off"**.
3. If not, check if the merchandise subtotal (d) is at least CNY 200. If true, apply **"CNY 20 off"**.
4. If not, check if the order includes a store-brand item (e). If true, apply **"Free shipping"**.
5. If none of the above conditions are met, default to **"No promotion"**.

## Retrieved Lessons
- **OD-od09-h10**: Apply "Double points" when the customer is a first-time order (a) and placed via the app (c).
- **OD-od09-h13**: Apply "CNY 20 off" when the order includes a store-brand item (e) and was placed on Saturday (f).
- **OD-od09-h16**: Apply "CNY 20 off" when the order has a store-brand item (e) and a subtotal of at least CNY 200 (d).

## Execution Checklist
- **Check a (first-time order)**: If true and c (app) is true → "Double points".
- **Check e (store-brand item) and f (Saturday)**: If both true → "CNY 20 off".
- **Check d (subtotal ≥ 200)**: If true → "CNY 20 off".
- **Check e (store-brand item)**: If true → "Free shipping".
- **Default**: "No promotion".

## Cautions
- Ensure conditions are evaluated in strict order: a → c → d → e → f.
- Prioritize "Double points" for first-time app orders.
- Verify that each fact is used exactly once across conditions.
- If multiple conditions are true, apply the first one in the evaluation sequence.