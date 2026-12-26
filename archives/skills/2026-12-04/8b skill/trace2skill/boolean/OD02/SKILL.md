# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Verify membership status (b) first. 2. Evaluate conditions in priority order: weekend (f) → store-brand (e) → subtotal (d). 3. Confirm numerical thresholds and categorical data (e.g., app vs website) before applying promotions. 4. Use default if all conditions fail.

## Store Evidence
Use the observations recorded for this store to guide the choice.

### Condition Evaluation Protocol
1. **Priority Order**: Evaluate conditions in this sequence: weekend (f) → store-brand (e) → subtotal (d). Saturday/Sunday placements trigger promotions immediately.
2. **Membership Check**: Verify membership status (b) separately before condition checks. Members receive enhanced benefits.
3. **Critical Verification**:
   - Confirm exact numeric subtotal (≥ CNY 200) using order data.
   - Explicitly check app usage (c) and first-order status (a) for eligibility.
   - Store-brand items (e) override other conditions if true.
4. **Default Fallback**: If all conditions fail, recheck all facts (a-f) systematically before selecting 'No promotion'.

### Promotion Mapping
- **Double points**: (a AND b) OR (c AND d)
- **CNY 20 off**: (e AND f) OR (d AND c)
- **Free shipping**: (f AND e) OR (a AND d)
- **Default**: None of the above

## References
Consult a linked note when its description applies to the order.


## References

[condition-evaluation.md](references/condition-evaluation.md) - Sequential evaluation protocol
[classification-evidence.md](references/classification-evidence.md) - Condition priority rules

## File references/classification-evidence.md

## Condition Priority Rules
- **Weekend orders (f)**: Always evaluated first due to direct promotion triggers
- **Store-brand items (e)**: Override other conditions if true
- **Membership (b)**: Checked separately before condition evaluation
- **Numerical thresholds**: Must match exact values (e.g., subtotal ≥ CNY 200)

## File references/condition-evaluation.md

## Condition Evaluation Protocol
1. Parse conditions in order: weekend (f) → store-brand (e) → subtotal (d)
2. Verify exact numeric values (e.g., subtotal ≥ CNY 200) and categorical data (e.g., app vs website)
3. Store-brand items (e) and weekend orders (f) override other conditions if true
4. Membership status (b) is checked separately before condition evaluation

