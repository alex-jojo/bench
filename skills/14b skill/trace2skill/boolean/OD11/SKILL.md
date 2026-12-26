# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
1. Systematically evaluate conditions in the specified order, checking each condition sequentially.
2. Cross-check all six facts (a-f) against explicit order fields (e.g., verify order_channel='app' for fact c).
3. Validate numerical thresholds directly from 'merchandise_subtotal_cny_before_discounts_excluding_shipping'.
4. Map order facts to conditions using references/condition-mapping.md.
5. Stop at the first true condition and cross-verify against all order facts for consistency.

## Store Evidence
Use the observations recorded for this store to guide the choice.

• Conditions must be evaluated in strict sequence, even if an earlier condition appears to match.
• Always verify numeric thresholds directly from the 'merchandise_subtotal_cny_before_discounts_excluding_shipping' field.
• Fact-field mappings:
  - a: order_count=0 (first order)
  - b: membership='Member' (not 'Regular customer')
  - c: order_channel='app' (not 'Website')
  - d: subtotal (before discounts/shipping) ≥ 200 CNY
  - e: item_brand='store' (not third-party)
  - f: order_day='Saturday' or 'Sunday'
• Use sequential validation: Evaluate each condition's facts in order, stopping at the first true match.

### Condition-Promotion Mapping
1. **Condition 1**: (a AND b) → 'Double points'
2. **Condition 2**: (e OR f) → 'CNY 20 off'
3. **Condition 3**: (c AND d) → 'Free shipping'
4. **Default**: 'No promotion' if all conditions fail.

### Examples
- Example 1: When a=1, b=1, c=1, d=1, e=1, f=0 (order placed on Wednesday), all conditions are false. The default 'No promotion' applies.
- Example 2: When a=False, b=True, c=True, d=True, e=False, f=True, all conditions are false, triggering the default.
- Example 3: When only fact d (subtotal ≥ CNY 200) is true, 'CNY 20 off' applies.
- Example 4: When a=true, b=false, c=false, d=true, e=false, f=true (H20), no conditions are met despite d being true, resulting in 'No promotion'.

### Condition Syntax Rules
- Conditions may combine facts with AND/OR (e.g., (a AND b) OR (e OR f)).
- Always evaluate each condition separately before applying the default.

### Membership Status Clarification
- Fact b ('Membership status is "Member"') is false only if the customer is a "Regular customer". This does not negate other facts (a, c, d, e, f).

## References
Consult a linked note when its description applies to the order.

[Promotion-Condition Mapping](references/condition-mapping.md): Rules for which facts trigger which promotions.
[Condition-Fact Mapping Guide](references/condition-mapping.md): Detailed mappings of facts (a-f) to conditions.


## File references/condition-mapping.md

```markdown
# Promotion-Condition Mapping

## Free shipping
- Requires fact d (subtotal ≥ CNY 200) AND fact c (placed via app)

## CNY 20 off
- Requires fact e (store-brand item) OR fact f (weekend order)

## Double points
- Requires fact a (first order) AND fact b (Member status)

## No promotion (default)
- Applied if all conditions fail

# Condition-Fact Mapping

Each condition uses exactly one of the six facts (a-f):

- Condition 1: (a AND b) → Facts a (first order) and b (member status)
- Condition 2: (e OR f) → Facts e (store-brand item) and f (weekend order)
- Condition 3: (c AND d) → Facts c (app placement) and d (CNY 200 subtotal)
```

