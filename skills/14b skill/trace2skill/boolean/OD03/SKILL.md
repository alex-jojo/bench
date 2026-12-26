# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
1. Verify all six facts (a-f) against the order data:
   a = first order (no prior completed orders)
   b = membership is 'Member' (not 'Regular customer')
   c = order placed via app
   d = subtotal ≥ CNY 200 (before discounts, excluding shipping)
   e = includes store-brand item
   f = placed on Saturday/Sunday
2. Evaluate conditions in priority order: (d AND e) → (f AND c) → (a AND b)
3. Apply the first true condition's mapped promotion; use default if all are false
4. Explicitly check for 'Regular customer' to falsify fact b
5. Validate each condition's truth value using the task's structured fact mapping

## Store Evidence
Use the observations recorded for this store to guide the choice.

### Fact Definitions
- **a**: Customer's first order (zero prior completed orders)
- **b**: Membership is 'Member' (not 'Regular customer')
- **c**: Order placed through the app
- **d**: Subtotal ≥ CNY 200 (before discounts, excluding shipping)
- **e**: Order contains a store-brand item
- **f**: Order placed on Saturday/Sunday

### Condition Evaluation Order
1. Check if (d AND e) → 'CNY 20 off'
2. If false, check (f AND c) → 'Free shipping'
3. If false, check (a AND b) → 'Double points'
4. Default: 'No promotion' if all are false

### Key Observations
- H13: Order placed via app (c), subtotal CNY 218 (d), includes store-brand item (e). These satisfy (c AND d AND e) but require strict priority evaluation.
- Membership status (b) is false if 'Regular customer' is present.
- When a=true, b=true, c=true, d=true, e=true, f=false: 'CNY 20 off' is applied (H12). When f=true, c=true, d=false, e=false: 'Free shipping' is applied (H06). When a=true, b=true, d=false, e=false, c=false, f=false: 'No promotion' is applied (H03).

## References
Consult a linked note when its description applies to the order.

[Condition-Fact Mapping](references/condition-mapping.md): Detailed breakdown of which facts apply to each condition.
[Condition-to-Promotion Mapping](references/condition-to-promotion.md): Examples of how fact combinations trigger specific promotions.
[Condition Examples](references/condition-examples.md): Detailed mappings of fact combinations to promotions


## File references/condition-examples.md

```markdown
# Condition Examples

## Promotion Mapping
- **Condition 1**: (d AND e) → CNY 20 off
- **Condition 2**: (f AND c) → Free shipping
- **Condition 3**: (a AND b) → Double points
- **Default**: No promotion

## Evaluation Order
Always check Condition 1 first, then Condition 2, then Condition 3.

## Example Cases
- H12: (a=true, b=true, c=true, d=true, e=true, f=false) → CNY 20 off
- H06: (f=true, c=true, d=false, e=false) → Free shipping
- H03: (a=true, b=true, d=false, e=false, c=false, f=false) → No promotion
```

## File references/condition-mapping.md

```markdown
# Condition-Fact Mapping

## Condition 1: CNY 20 off
- Requires: d (subtotal ≥ CNY 200) AND e (store-brand item)

## Condition 2: Free shipping
- Requires: f (weekend order) AND c (app placement)

## Condition 3: Double points
- Requires: a (first order) AND b (Member status, not Regular customer)

## Default: No promotion
- Applied when all conditions 1-3 are false
```

## File references/condition-to-promotion.md

```markdown
# Condition-to-Promotion Examples

### Priority 1: (d AND e)
- d: Subtotal ≥ CNY 200
- e: Store-brand item present
→ 'CNY 20 off'

### Priority 2: (f AND c)
- f: Weekend order
- c: App placement
→ 'Free shipping'

### Priority 3: (a AND b)
- a: First order
- b: Member status (not Regular customer)
→ 'Double points'

Default if all false: 'No promotion'
```

