# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Check conditions in **exact order**: first-order status (a), membership (b), app placement (c), subtotal (d), store-brand item (e), or weekend (f). 2. Apply the first true condition's promotion. 3. If no conditions apply, default to 'No promotion'. 4. Prioritize subtotal checks (d) for 'CNY 20 off' eligibility. 5. Always verify order_day matches 'Saturday'/'Sunday' exactly for fact f.

## Store Evidence
Use the observations recorded for this store to guide the choice.

1. Evaluate conditions in **exact order**: (a) first order → (b) membership ('Member') → (c) app placement ('App') → (d) subtotal ≥ CNY 200 → (e) store-brand item → (f) weekend. Use the first true condition's promotion. 2. Verify numerical fields (e.g., `prior_completed_orders` = 0, `merchandise_subtotal_cny_before_discounts_excluding_shipping` ≥ 200) and exact string matches (e.g., 'Saturday', 'Sunday', 'App'). 3. **Fact f (weekend)** takes precedence over subtotal (d) or store-brand (e) checks. 4. Map conditions to promotions: (a) → 'No promotion', (b) → 'Double points', (c) → 'CNY 20 off', (d) → 'Free shipping', (e) → 'Double points', (f) → 'CNY 20 off'. 5. Default to 'No promotion' if all conditions are false.

## References
Consult a linked note when its description applies to the order.

[condition-order.md](references/condition-order.md): Prioritizes weekend checks (f) over subtotal (d) and store-brand (e). [condition-evaluation.md](references/condition-evaluation.md): Explains boolean logic (AND/OR) and promotion mapping for complex condition interactions.


## File references/condition-evaluation.md

## Condition Evaluation

1. Check condition a (first order) first
2. Then check condition b (membership)
3. Then check condition c (app placement)
4. Use the default only if all three are false

Always verify the order of evaluation and ensure no fact is reused across conditions.

## File references/condition-order.md

## Condition Evaluation Priority
1. **Check fact f (Saturday/Sunday) first** — this condition takes precedence over subtotal (d) or store-brand (e).
2. If fact f is true, apply its promotion immediately.
3. If false, evaluate remaining conditions in order: a, b, c, d, e.
4. Only use the default if all conditions are false.

