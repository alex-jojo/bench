# Determine Promotion Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion for an order based on predefined conditions evaluated in order. The first true condition determines the promotion; if none apply, "No promotion" is used.

## Possible Strategies
1. Check if the order meets **d (subtotal ≥ CNY 200)** and **f (Saturday)**. If true, apply "Free shipping".
2. If not, check if the order meets **a (first order)** and **b (member)**. If true, apply "Double points".
3. If not, check if the order meets **e (store-brand item)** and **c (app)**. If true, apply "CNY 20 off".
4. If none of the above, apply "No promotion".

## Retrieved Lessons
- **OD-od05-h05**: If the order meets **d (subtotal ≥ CNY 200)** and **f (Saturday)**, the promotion is "Free shipping".
- **OD-od05-h03**: A subtotal of CNY 218 (≥200) triggers "CNY 20 off", but this is overridden by "Free shipping" if Saturday is also true.
- **OD-od05-h04**: If the order is placed on Saturday (f), "Free shipping" applies, even if other conditions like membership (b) or app (c) are true.

## Execution Checklist
- **Check d (subtotal ≥ CNY 200)**: The order's subtotal is 218 (true).
- **Check f (Saturday)**: The order day is Saturday (true).
- **Apply "Free shipping"**: Since both d and f are true, "Free shipping" is the first true condition.

## Cautions
- Ensure the order of conditions is strictly followed: **d and f → a and b → e and c**.
- Verify that each fact is used exactly once across the three conditions.
- If the order day is not Saturday (e.g., Wednesday), the promotion defaults to "CNY 20 off" if the subtotal meets the threshold.
- Always prioritize the first true condition in the ordered sequence.