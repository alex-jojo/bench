# Promotion Determination Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from the given options based on the order's attributes and the store's conditional rules.

## Possible Strategies
1. Check if the customer is a first-order (a) and apply "Double points" if true.
2. Check if the customer is a member (b) or the order includes a store-brand item (e), apply "CNY 20 off" if true.
3. Check if the subtotal is ≥CNY 200 (d) or the order was placed on a weekend (f), apply "Free shipping" if true.
4. Default to "No promotion" if none of the conditions apply.

## Retrieved Lessons
- If the customer is a member (b), the promotion is "CNY 20 off" (OD-od12-h07).
- If the customer is a first-order member (a AND b), the promotion is "Double points" (OD-od12-h17).
- If the order includes a store-brand item (e) or is placed on a weekend (f), the promotion is "CNY 20 off" (OD-od12-h01).
- If the subtotal is ≥CNY 200 (d), the promotion is "Free shipping" (OD-od12-h10).

## Execution Checklist
- **Check a (first order):** The customer has 2 prior orders → **False**.
- **Check b OR e (member or store-brand item):** 
  - b (member) is **False** (customer is "Regular customer").
  - e (store-brand item) is **True** (product_brands = "Includes a store-brand item").
  → **True** → Apply "CNY 20 off".
- **Check d OR f (subtotal ≥200 or weekend):** 
  - d (subtotal ≥200) is **True** (218 CNY).
  - f (weekend) is **False** (order_day = "Wednesday").
  → **True** → "Free shipping" is a possible option, but it is not the first true condition.
- **Default:** "No promotion" if none of the conditions apply.

## Cautions
- Conditions must be evaluated in strict order. The first true condition determines the promotion.
- Ensure factual accuracy: "Regular customer" makes b false, and "Website" makes c false.
- Overlapping conditions (e.g., d and e) do not override the first true condition.
- Environment feedback always overrides the generated skill.