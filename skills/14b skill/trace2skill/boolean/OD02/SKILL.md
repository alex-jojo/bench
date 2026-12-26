# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
1. Evaluate the three ordered conditions sequentially:
   a) Check if (a AND b) → 'Double points'
   b) Check if (c AND d) → 'CNY 20 off'
   c) Check if (e OR f) → 'Free shipping'
2. Apply the first true condition's promotion.
3. If all conditions are false, use the default promotion ('No promotion').
4. Verify numeric thresholds (e.g., CNY 200 subtotal) and categorical facts (e.g., 'Member' vs. 'Regular customer') explicitly.
5. Cross-reference order fields with Store Evidence to confirm fact mappings.

## Store Evidence
Use the observations recorded for this store to guide the choice.

### Systematic Evaluation Constraints
- **Fact Usage**: Each of the six facts (a-f) must be used exactly once across the three conditions.
- **Condition Order**: Evaluate (a AND b) → 'Double points' first, then (c AND d) → 'CNY 20 off', then (e OR f) → 'Free shipping'.
- **Validation Steps**:
  1. Confirm membership status ('Member' vs. 'Regular customer') for fact b.
  2. Verify merchandise subtotal (≥ CNY 200) for fact d.
  3. Ensure store-brand item presence for fact e.
  4. Confirm weekend order (Saturday/Sunday) for fact f.
- **Default Rule**: Apply 'No promotion' only if all three conditions are explicitly false.

## References
Consult a linked note when its description applies to the order.

[Condition-Promotion Mapping](references/condition-promotion-mapping.md): Explicit linkage between conditions and their corresponding promotions.


## File references/condition-promotion-mapping.md

```markdown
# Condition-Promotion Mapping

Each condition maps to a specific promotion:

| Condition        | Promotion       |
|------------------|-----------------|
| (a AND b)        | Double points   |
| (c AND d)        | CNY 20 off      |
| (e OR f)         | Free shipping   |
| Default          | No promotion    |

**Evaluation Order**: Conditions are evaluated sequentially. The first true condition determines the promotion. All six facts (a-f) are used exactly once across the three conditions.
```

