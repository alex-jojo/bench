# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
1. Map order fields to boolean facts using the Store Evidence table.
2. Evaluate conditions in the specified order: check Condition 1 (a AND e) → "Double points", then Condition 2 (c AND d) → "CNY 20 off", then Condition 3 (b AND f) → "Free shipping". Apply the first true condition's promotion.
3. If all conditions are false, apply the default 'No promotion'.
4. For membership status, use exact string comparison ('Member' vs. 'Regular customer').
5. Explicitly verify numeric thresholds (e.g., CNY 200 subtotal) against order data.

## Store Evidence
Use the observations recorded for this store to guide the choice.

### Critical Evaluation Rules
- **Condition Order**: Always evaluate in this sequence: 1) Check if **a (first order)** AND **e (store-brand item)** → "Double points"; 2) Check if **c (app order)** AND **d (CNY 200 subtotal)** → "CNY 20 off"; 3) Check if **b (Member status)** AND **f (weekend order)** → "Free shipping". Default to "No promotion" if all are false.
- **Membership Check**: 'Member' must be an exact string match; 'Regular customer' negates fact b.
- **Field Mapping**: Cross-reference:
  - `merchandise_subtotal_cny_before_discounts_excluding_shipping` → fact d
  - `membership_status` → fact b
  - `order_placed_on` → fact f
  - `order_channel` → fact c
  - `is_first_order` → fact a
  - `includes_store_brand_item` → fact e
- **Validation**: Never infer unstated facts; explicitly verify numeric thresholds (e.g., CNY 200).

| Condition | Facts | Promotion |
|---|---|---|
| Condition 1 | (a AND e) | Double points |
| Condition 2 | (c AND d) | CNY 20 off |
| Condition 3 | (b AND f) | Free shipping |
| Default | All conditions false | No promotion |

Explicitly check the 'product_brands' field to validate fact e (store-brand item inclusion). Prioritize numeric thresholds (e.g., subtotal ≥200) over combinatory conditions when multiple facts apply.

## References
Consult a linked note when its description applies to the order.

- [Condition Evaluation Order](references/condition-evaluation.md): Detailed steps for processing conditions in sequence.
- [Condition Mapping](references/condition-mapping.md): Direct mapping of facts a-f to promotion conditions
- [Order Field Checklist](references/order-field-checklist.md): Systematic verification steps for all order fields
- [Condition Evaluation Examples](references/condition-examples.md): Detailed examples of how facts map to promotion conditions


## File references/condition-evaluation.md

```markdown
## Condition Evaluation Protocol
1. Check if **a (first order)** AND **e (store-brand item)** is true:
   - Verify `is_first_order` field for fact a
   - Verify `includes_store_brand_item` for fact e
2. If false, check if **c (app order)** AND **d (CNY 200 subtotal)** is true:
   - Verify `order_channel` for fact c
   - Verify `merchandise_subtotal_cny_before_discounts_excluding_shipping` ≥ CNY 200 for fact d
3. If false, check if **b (Member)** AND **f (weekend order)** is true:
   - Verify `membership_status` == 'Member' for fact b
   - Verify `order_placed_on` is Saturday/Sunday for fact f
4. If all false, apply default promotion
```

## File references/condition-examples.md

# Condition Evaluation Examples

## Example 1: Double points
- Condition: (a = true) AND (e = true)
- Facts: First order (a) + store-brand item (e)
- Result: Double points promotion applies

## Example 2: CNY 20 off
- Condition: (c = true) AND (d = true)
- Facts: App order (c) + subtotal ≥ CNY 200 (d)
- Result: CNY 20 discount applies

## Example 3: Free shipping
- Condition: (b = true) AND (f = true)
- Facts: Member status (b) + weekend placement (f)
- Result: Free shipping applies

## File references/condition-mapping.md

```markdown
# Condition Mapping

## Fact-to-Condition Relationships
- Condition 1: (a AND e) → "Double points"
- Condition 2: (c AND d) → "CNY 20 off"
- Condition 3: (b AND f) → "Free shipping"
- Default: "No promotion"

## Evaluation Order
Always evaluate Condition 1 → Condition 2 → Condition 3, using the first true condition.
```

## File references/order-field-checklist.md

```markdown
# Order Field Checklist

1. Check 'prior_orders' field to validate fact a (first order)
2. Verify 'membership_status' equals "Member" for fact b
3. Confirm 'order_channel' is "app" for fact c
4. Validate 'subtotal' ≥200 for fact d
5. Inspect 'product_brands' to confirm store-brand inclusion (fact e)
6. Check 'order_day' for Saturday/Sunday (fact f)
```

