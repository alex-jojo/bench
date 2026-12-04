# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
1. Evaluate the three conditions in order (Condition 1 → Condition 2 → Condition 3).
2. For each condition, check if its logical expression (using AND/OR) is true.
3. Apply the first true condition's promotion.
4. If all conditions are false, apply the default promotion.
5. Verify the promotion matches the four-option set: ['Double points', 'CNY 20 off', 'Free shipping', 'No promotion'].

## Store Evidence
Use the observations recorded for this store to guide the choice.

### Fact Definitions
- **a**: First order (no prior completed orders)
- **b**: Membership status is 'Member' (not 'Regular customer')
- **c**: Order placed through the app
- **d**: Merchandise subtotal ≥ CNY 200 (before discounts, excluding shipping)
- **e**: Order includes a store-brand item
- **f**: Order placed on Saturday/Sunday

### Condition Mapping
Each condition combines these facts using AND/OR, with all six facts used exactly once across the three conditions:
- **Condition 1**: (a AND b AND c) → 'Double points'
- **Condition 2**: (d OR e) → 'CNY 20 off'
- **Condition 3**: (f) → 'Free shipping'
- **Default**: 'No promotion'

Example: For 'Double points', confirm a (first order), b (Member), and c (placed via app). If true, apply 'Double points' and skip further checks.

## References
Consult a linked note when its description applies to the order.

[Condition-Promotion Mapping](references/condition-mapping.md): Detailed examples of how facts map to promotions.
[Condition Evaluation Order](references/condition-order.md): Detailed explanation of priority sequence for applying store rules


## File references/condition-mapping.md

```markdown
# Condition-Promotion Mapping

## Double points
- Requires: a (first order) AND b (Member) AND c (placed via app)
- Example: First-time Member placing an order via the app

## CNY 20 off
- Requires: d (subtotal ≥ CNY200) OR e (store-brand item)
- Example: Order with subtotal ≥ CNY200 (d) or includes a store-brand item (e)

## Free shipping
- Requires: f (placed on weekend)
- Example: Order placed on Saturday or Sunday

## No promotion
- Default when none of the above conditions match
```

## File references/condition-order.md

```markdown
# Condition Evaluation Order

Always evaluate the three conditions in sequence (Condition 1 → Condition 2 → Condition 3). Each condition is a logical expression combining facts a-f. The first true condition determines the promotion, with the default applied only if all conditions fail.

## Example
If Condition 1 = (a AND b AND c), Condition 2 = (d OR e), and Condition 3 = (f), evaluate them in numerical order and stop at the first match.
```

