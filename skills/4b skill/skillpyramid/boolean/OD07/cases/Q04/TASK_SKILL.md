# Promotion Decision Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion (Double points, CNY 20 off, Free shipping, or No promotion) based on order attributes and condition priority.

## Possible Strategies
Evaluate conditions in order of precedence (a, b, c, d, e, f). The first true condition determines the promotion. If none are true, apply the default "No promotion."

## Retrieved Lessons
- **First-order customers (a)**: Map to "CNY 20 off" (OD-od07-h09).
- **Store-brand items (e) + weekend (f)**: Map to "CNY 20 off" (CNY-20-OFF-PROMOTION).
- **Weekend orders (f)**: Map to "Free shipping" (OD-od07-h14).
- **Subtotal ≥ 200 (d)**: Map to "Free shipping" (OD-od07-h02).
- **Member (b) + store-brand (e)**: Map to "CNY 20 off" (CNY-20-OFF-PROMOTION).

## Execution Checklist
1. **Check a (first order)**: If true → "CNY 20 off".
2. If a is false, check **b (member)** and **e (store-brand)**: If both true → "CNY 20 off".
3. If not, check **e (store-brand) + f (weekend)**: If both true → "CNY 20 off".
4. If not, check **d (subtotal ≥ 200) + f (weekend)**: If both true → "Free shipping".
5. If not, check **f (weekend)**: If true → "Free shipping".
6. If none apply → "No promotion".

## Cautions
- Conditions must be evaluated in strict priority order (a > b&e > e&f > d&f > f > default).
- Ensure each fact (a, b, c, d, e, f) is used exactly once across conditions.
- "CNY 20 off" is the default for first orders (a) and combinations involving store-brand items (e) or weekends (f).
- "Free shipping" applies only if the order is placed on a weekend (f) and no higher-priority condition is met.
- Always prioritize the first true condition in the ordered sequence.