# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Read the order's six facts (a-f). 2. Evaluate conditions in this strict sequence: f → a → b → c → d → e. 3. Select the first true condition's mapped promotion (f=No promotion, a=Double points, b=Double points, c=CNY 20 off, d=Free shipping, e=Free shipping). 4. If all conditions false, use default 'No promotion'. 5. Validate all numerical thresholds (e.g., subtotal ≥200) against the order's explicit values.

## Store Evidence
Use the observations recorded for this store to guide the choice.

### Condition Order Checklist
1. Evaluate conditions in exact sequence: **a → b → c → d → e → f** (as per task definition)
2. Select first true condition's mapped promotion
3. Use default only if all conditions are false

### Promotion Mapping
- **Double points**: [a (first order) AND b (member)]
- **CNY 20 off**: [e (store-brand item)]
- **Free shipping**: [f (Saturday/Sunday)]
- **No promotion**: [default]

### Verification Steps
- Confirm order_channel field explicitly (e.g., 'App' for condition c)
- Validate order_day is 'Saturday' for fact f
- Ensure membership_status is exactly 'Member' for fact b
- Verify merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200 for fact d
- Cross-check condition-promotion alignment with task structure

## References
Consult a linked note when its description applies to the order.


## References

- [Condition Mapping](references/condition-mapping.md): Detailed promotion-to-condition relationships
- [Condition Evaluation](references/condition-evaluation.md): Prioritization logic and Saturday/Sunday rules

## File references/condition-evaluation.md

## Condition Evaluation Protocol
1. **Saturday/Sunday Check (Fact f)**: Always evaluate first. If true, apply 'No promotion' immediately.
2. **First Order (Fact a)**: Overrides all other conditions if true.
3. **Membership (Fact b)**: Valid members get 'Double points'.
4. **App Channel (Fact c)**: App orders qualify for 'CNY 20 off'.
5. **Subtotal (Fact d)**: ≥CNY 200 triggers 'Free shipping'.
6. **Store-Brand Item (Fact e)**: Applies only if all prior conditions are false.
7. **Default**: 'No promotion' if none apply.

## File references/condition-mapping.md

## Promotion Condition Mapping

### Double points
- Requires: a (first order) AND b (member)
- Exclusive: No other condition can override

### CNY 20 off
- Triggers: e (store-brand item)
- Overrides: Only if evaluated before d (subtotal)

### Free shipping
- Applies: f (Saturday/Sunday)
- Exclusive: No other condition can override

### Default (No promotion)
- Applies when: All conditions (a-f) are false

