# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Cross-check each of the six facts (a-f) against explicit order fields:
   - a: Check 'prior_orders' field for zero completed orders
   - b: Verify 'membership_status' is exactly 'Member'
   - c: Confirm 'order_channel' is 'App' (not 'Website')
   - d: Validate 'subtotal' >= 200 CNY before discounts
   - e: Check for at least one 'store_brand' item in merchandise
   - f: Verify 'order_date' is Saturday/Sunday
2. Evaluate conditions in strict sequence: Condition 1 (a AND d) → CNY 20 off; Condition 2 (e OR f) → Free shipping; Condition 3 (b AND c) → Double points; Default → No promotion
3. Stop at the first true condition; apply default if all fail
4. Consult references for detailed condition-to-promotion mappings when needed

## Store Evidence
Use the observations recorded for this store to guide the choice.

| Fact | Description | Promotion Relevance |
|------|-------------|---------------------|
| a | First-time order | Triggers CNY 20 off (Condition 1) |
| b | Membership status = 'Member' | Enables Double points (Condition 3) |
| c | Order placed via app | Enables Double points (Condition 3) |
| d | Subtotal ≥ CNY 200 | Triggers CNY 20 off (Condition 1) |
| e | Store-brand item present | Triggers Free shipping (Condition 2) |
| f | Weekend order | Triggers Free shipping (Condition 2) |

Key fact-to-condition mappings:
- Condition 1: (a AND d) → CNY 20 off
- Condition 2: (e OR f) → Free shipping
- Condition 3: (b AND c) → Double points
- Default: No promotion

**Examples**:
- **H05**: a=true + c=true triggered CNY 20 off despite d=false and e=false
- **H06**: e=true + f=true triggered Free shipping (Condition 2) first
- **H10**: b=true + c=true triggered Double points (Condition 3)
- **Weekend + Membership**: b=true + f=true triggered CNY 20 off (Condition 1) if a=true and d=true
- **H19**: a=true + d=true + e=true triggered Free shipping (Condition 2) despite other facts

## References
Consult a linked note when its description applies to the order.

[Condition Evaluation Examples](references/condition-evaluation.md) - Detailed examples of ordered condition checks
[Condition Mapping Details](references/classification-evidence.md) - Fact/condition/promotion relationships
[Promotion Condition Mapping](references/condition-mapping.md) - Alignment of evaluation conditions to promotion options


## File references/classification-evidence.md

```markdown
# Condition Mapping Details

## Fact-to-Condition Mapping
| Fact | Condition | Promotion |
|------|-----------|-----------|
| a AND d | Condition 1 | CNY 20 off |
| e OR f | Condition 2 | Free shipping |
| b AND c | Condition 3 | Double points |
| Default | No matching conditions | No promotion |

## Evaluation Priority
1. Check for explicit false facts (e.g., 'Regular customer' invalidates b)
2. Evaluate conditions in order: check Condition 1 → if false, check Condition 2 → if false, check Condition 3 → apply default
```

## File references/condition-evaluation.md

```markdown
# Condition Evaluation Guide

## Evaluation Workflow
1. Verify all six facts (a-f) explicitly
2. Evaluate conditions in sequence:
   - Condition 1: (a AND d) → CNY 20 off
   - Condition 2: (e OR f) → Free shipping
   - Condition 3: (b AND c) → Double points
3. Stop at first true condition; apply default if all fail

## Logical Operator Checks
- For (a AND d): Both facts must be true
- For (e OR f): Either fact must be true
- For (b AND c): Both facts must be true

## Fact Validation Examples
- e is invalidated by 'Third-party brands only'
- b is false if customer is a 'Regular customer'
```

## File references/condition-mapping.md

```markdown
# Condition-Promotion Mapping

## Evaluation Sequence
1. **Condition 1**: (a AND d) → "CNY 20 off"
2. **Condition 2**: (e OR f) → "Free shipping"
3. **Condition 3**: (b AND c) → "Double points"
4. **Default**: "No promotion"

## Fact-Field Mapping
- a: prior_orders == 0
- b: membership_status == 'Member'
- c: order_channel == 'App'
- d: subtotal >= 200 CNY
- e: store_brand_item_count >= 1
- f: order_date in [Saturday, Sunday]
```

