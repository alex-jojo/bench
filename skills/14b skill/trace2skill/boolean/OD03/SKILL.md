# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Evaluate conditions in the exact sequence: Condition 1 (d) → Condition 2 (a AND c) → Condition 3 (e OR f), applying the first true condition.
2. Explicitly verify each fact (a-f) against the order data, especially membership status (b), which is false if 'Regular customer' is present.
3. Validate order channel (c), store-brand item (e), and weekend status (f) directly from order metadata.
4. Confirm all six facts (a-f) are used exactly once across the three conditions.
5. If no conditions are met, apply the default promotion ('No promotion').
6. Check for 'Regular customer' status first, as it invalidates fact b (membership).

## Store Evidence
Use the observations recorded for this store to guide the choice.

### Fact Definitions
- **a**: First order (no prior completed orders)
- **b**: Membership is "Member" ("Regular customer" makes this false)
- **c**: Order placed through the app
- **d**: Subtotal ≥ CNY 200 (excludes shipping)
- **e**: Contains store-brand item
- **f**: Placed on Saturday/Sunday

### Critical Failure Patterns
- Misordered condition evaluation (must follow d → a&c → e|f)
- Membership status verification (b is false if 'Regular customer')
- Label mapping confusion (use references/condition-mapping.md)
- Weekend priority misapplication (f must be checked in Condition 3)
- Systematic checklist omission (verify all six facts explicitly)
- Default promotion applied prematurely

### Observed Condition-to-Promotion Mappings
- **Condition 1**: (d) → 'CNY 20 off'
- **Condition 2**: (a AND c) → 'Double points'
- **Condition 3**: (e OR f) → 'Free shipping'
- **Default**: 'No promotion'

## References
Consult a linked note when its description applies to the order.

[condition-mapping.md](references/condition-mapping.md): For detailed condition-to-promotion mappings and evaluation examples.
[condition-evaluation.md](references/condition-evaluation.md): Use when constructing conditions with logical operators (AND/OR) or evaluating membership-dependent promotions.
[weekend-promotion.md](references/weekend-promotion.md): Detailed evaluation steps for Saturday/Sunday orders.
[condition-logic.md](references/condition-logic.md): Examples of how facts map to conditions and promotions.


## File references/condition-evaluation.md

```markdown
## Condition Evaluation Guide

### Key Rules
- **Membership Priority**: Evaluate fact b (membership status) first, as it disqualifies 'Member'-dependent promotions when 'Regular customer' is present.
- **Logical Operators**: Use explicit AND/OR when combining facts (e.g., `a AND b` for 'Double points', `d OR e` for 'Free shipping').
- **Validation Checklist**: For each condition, verify:
  1. All required facts are present.
  2. Logical operators are correctly applied.
  3. No conflicting facts (e.g., 'Regular customer' invalidates fact b).
```

## File references/condition-logic.md

```markdown
# Condition Logic Examples

## Free Shipping
**Condition**: (e OR f)
*Requires: store-brand item OR weekend order*

## Double Points
**Condition**: (a AND c)
*Requires: first order AND app placement*

## CNY 20 Off
**Condition**: (d)
*Requires: subtotal ≥ CNY 200*

## Default (No Promotion)
Applied when all conditions are false.
```

## File references/condition-mapping.md

```markdown
# Condition-Promotion Mapping Guide

## Evaluation Order
Conditions are evaluated in this sequence:
1. [Condition 1: d (subtotal ≥ CNY 200)] → "CNY 20 off"
2. [Condition 2: a AND c (first order + app)] → "Double points"
3. [Condition 3: e OR f (store-brand item + weekend)] → "Free shipping"

## Fact Verification Rules
- b (membership) is false if 'Regular customer' is present
- e (store-brand item) requires explicit item verification
- f (weekend) checks order date against Saturday/Sunday

## Label Confusion Prevention
- "CNY 20 off" applies only to condition 1 (d)
- "Double points" applies only to condition 2 (a AND c)
- "Free shipping" applies only to condition 3 (e OR f)
```

## File references/weekend-promotion.md

```markdown
# Weekend Promotion Evaluation

## Key Rules
- If fact f (weekend order) is true, it triggers Condition 3 (e OR f) → 'Free shipping'
- Weekend promotions typically override other conditions unless explicitly stated otherwise.
- Always check order_day field against 'Saturday' or 'Sunday' literally.

## Common Pitfalls
- Assuming weekend orders automatically qualify for promotions without verifying other conditions.
- Failing to check if weekend status is the first applicable condition.
```

