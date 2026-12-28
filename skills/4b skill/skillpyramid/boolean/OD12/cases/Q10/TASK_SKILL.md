# Determine Promotion Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on the order's attributes.

## Possible Strategies
1. Check if the customer is a first-time order (a). If true, apply "Double points".
2. Check if the customer is a member (b). If true, apply "Double points".
3. Check if the order was placed via the app (c). If true, apply "Free shipping".
4. Check if the subtotal meets the threshold (d). If true, apply "CNY 20 off".
5. Check if the order includes a store-brand item (e). If true, apply "CNY 20 off".
6. Check if the order was placed on Saturday/Sunday (f). If true, apply "Free shipping".

## Retrieved Lessons
- **OD-od12-h03**: Membership status (b) triggers "Double points".
- **OD-od12-h19**: Membership (b) and app (c) together trigger "Double points".
- **OD-od12-h05**: Membership (b) and app (c) together trigger "CNY 20 off".
- **OD-od12-h20**: App (c) triggers "Free shipping".
- **OD-od12-h18**: App (c) and subtotal (d) together trigger "CNY 20 off".

## Execution Checklist
1. **Check a (first order)**: The customer has 2 prior orders → **False**.
2. **Check b (membership)**: The customer is a member → **True**. Apply **"Double points"**.
3. **Check c (app)**: The order was placed via the app → **True**, but condition 2 is already true.
4. **Check d (subtotal)**: Subtotal is 86 CNY → **False**.
5. **Check e (store-brand)**: Order includes store-brand item → **True**, but condition 2 is already true.
6. **Check f (Saturday)**: Order placed on Saturday → **True**, but condition 2 is already true.

## Cautions
- Conditions must be evaluated in strict order. Overlapping facts (e.g., store-brand item) may influence later conditions but not override earlier true conditions.
- If the first true condition is membership (b), "Double points" is the correct promotion.
- If the first true condition is app (c), "Free shipping" is the correct promotion.
- If the first true condition is subtotal (d) or store-brand (e), "CNY 20 off" is the correct promotion.
- Always prioritize the first true condition in the sequence.