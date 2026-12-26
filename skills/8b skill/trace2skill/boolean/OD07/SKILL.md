# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Check condition order: a (first order) → b (member) → c (app) → d (subtotal ≥200) → e (store-brand) → f (weekend). Use first true condition.
2. Validate facts against order fields exactly (e.g., 'app' vs 'Website'). For f, cross-reference order_day with 'Saturday'/'Sunday' explicitly.
3. Apply promotion linked to first true condition. If multiple facts apply (e.g., e and f), use the condition that appears first in the sequence.
4. Confirm defaults last: 'No promotion' applies only if all conditions and the default are false.

## Store Evidence
Use the observations recorded for this store to guide the choice.

### Condition Evaluation
1. Evaluate in strict sequence: a → b → c → d → e → f. Use this mapping:
   - a = 'Double points'
   - b = 'CNY 20 off'
   - c = 'Free shipping'
   - d = 'No promotion'
   - e = 'CNY 20 off'
   - f = 'Double points'
2. Verify all six facts are used exactly once across conditions. For e/f: if both true, select 'CNY 20 off'. For app channel (c): prioritize over d/e/f if true. For date validation (f): explicitly check 'Saturday'/'Sunday' fields.
3. Default: 'No promotion' only if all conditions fail.

## References
- [Condition Examples](references/condition-evaluation.md)
- [Date Validation](references/date-validation.md)
- [Weekend Promotions](references/weekend-promotion.md)


## File references/condition-evaluation.md

## Condition Evaluation Examples
- **Double points** = a (first order) or f (weekend)
- **CNY 20 off** = b (member) or e (store-brand)
- **Free shipping** = c (app) and d (subtotal ≥200)
- Always verify facts against order fields before mapping to promotions

## File references/date-validation.md

## Date Validation Guidance
Extract order_day field directly. Cross-reference with predefined weekend values ('Saturday', 'Sunday'). Avoid assumptions about date formats or timezone differences.

## File references/weekend-promotion.md

## Weekend Promotion Handling
1. Check if app channel (c) is true - if yes, apply 'CNY 20 off'
2. If app channel is false, check if subtotal ≥200 (d) - if yes, apply 'Free shipping'
3. If neither, use default promotion

