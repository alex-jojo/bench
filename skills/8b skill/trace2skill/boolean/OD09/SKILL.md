# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Read order fields in exact sequence.
2. Validate all facts against task definitions.
3. Apply conditions in this order: Condition 1 (a, b, c) → Condition 2 (d OR e) → Condition 3 (f).
4. Select the first true condition's mapped promotion.
5. Default to 'No promotion' if all conditions fail.

**Key Rule**: Conditions are evaluated in the exact order provided in the task definition.

## Store Evidence
Use the observations recorded for this store to guide the choice.

### Condition Evaluation Order
1. **Condition 1**: Check if the order is the customer's first (a) AND membership is 'Member' (b) AND placed via app (c). Apply 'Double points' if true.
2. **Condition 2**: Verify subtotal (d) ≥ CNY 200 OR includes store-brand item (e). Apply 'CNY 20 off' (d) or 'Double points' (e) if true.
3. **Condition 3**: Check if order was placed on Saturday/Sunday (f). Apply 'Free shipping' if true.

### Membership Validation
- 'Member' status is only true if explicitly stated.
- 'Regular customer' explicitly negates 'Member' status.
- Always cross-check facts directly from order fields.

### Field Verification
- Confirm 'Saturday/Sunday' in order_day field.
- Ensure subtotal ≥ CNY 200 before discounts.
- Check for explicit store-brand item inclusion.

[Condition-Promotion Mapping](references/condition-promotion-mapping.md)

## References
Consult a linked note when its description applies to the order.

- [Condition Evaluation Examples](references/condition-evaluation.md)


## File references/condition-evaluation.md

## Condition Evaluation Examples

### Example 1:
- Facts: a=true, b=true, c=true → Condition 1 (a AND b AND c) is true → Apply 'Double points'.
- Facts: d=true, e=false, f=false → Condition 2 (d OR e) is true → Apply 'CNY 20 off'.

### Example 2:
- Facts: a=false, b=false, c=false, d=false, e=false, f=false → Default option applies.

### Key Rule:
Conditions are evaluated in the exact order provided in the task definition.

## File references/condition-promotion-mapping.md

### Condition-Promotion Mapping

| Condition | Promotion         |
|-----------|------------------|
| f         | Free shipping    |
| d         | CNY 20 off       |
| e         | Double points    |

