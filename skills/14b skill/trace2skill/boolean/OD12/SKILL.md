# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
1. Parse order fields to extract facts (a-f) with special attention to membership status contradictions
2. Evaluate conditions in strict order (Condition 1 → Condition 2 → Condition 3). The first true condition determines the promotion, regardless of subsequent conditions.
3. If none of the conditions are met, apply the default promotion.
4. Verify that each condition uses the correct facts (a-f) from the task structure.
5. Each of the six facts is used exactly once across all conditions.

## Store Evidence
Use the observations recorded for this store to guide the choice.

### Field-to-Fact Mapping
Cross-check each order field against the six facts (a-f) with exact string matching:
- order_channel: 'App' → fact c (true), 'Website' → fact c (false)
- membership_status: 'Member' → fact b (true), 'Regular customer' → fact b (false)
- subtotal: ≥200 CNY → fact d (true)
- items: contains store-brand → fact e (true)
- order_date: Saturday/Sunday → fact f (true)

### Condition Evaluation Order
1. **Condition 1**: (a AND c) → "Double points"
2. **Condition 2**: (d AND e) → "CNY 20 off"
3. **Condition 3**: (f OR b) → "Free shipping"
4. **Default**: "No promotion"

Each fact (a-f) is used exactly once across conditions. Verify conditions in this order, using logical operators as defined.

### Promotion Mapping
| Condition | Promotion |
|---------|----------|
| Condition 1 | Double points |
| Condition 2 | CNY 20 off |
| Condition 3 | Free shipping |
| Default | No promotion |

### Validation Rules
1. Check membership status: "Member" = true, "Regular customer" = false
2. Verify contradictions: If order states "Regular customer", explicitly invalidate fact (b)
3. Prioritize numeric thresholds (e.g., subtotal ≥ CNY 200) before other factors

### Historical Failures
Agents often: (1) Skip early conditions (e.g., a AND c) and (2) Apply promotions based on partial facts (e.g., d alone). Always validate full condition dependencies and follow evaluation order strictly.

## References
Consult a linked note when its description applies to the order.

- [Condition Evaluation Examples](references/condition-evaluation.md): Detailed examples of how to parse and validate condition syntax (e.g., (a AND c) → Double points).


## File references/condition-evaluation.md

---
name: condition-evaluation
description: How to parse and validate promotion conditions
---

## Condition Validation Checklist

### Example 1: 'Double points' (Condition 1)
**Syntax**: (a AND c)
**Validation**:
- Check `prior_completed_orders == 0` (a = true)
- Check `order_channel == 'App'` (c = true)
- If both true, apply promotion and stop evaluation.

### Example 2: 'CNY 20 off' (Condition 2)
**Syntax**: (d AND e)
**Validation**:
- Check `subtotal >= 200` (d = true)
- Check `store_brand_item_present == true` (e = true)
- If both true, apply promotion.

### Example 3: 'Free shipping' (Condition 3)
**Syntax**: (f OR b)
**Validation**:
- Check `order_date == weekend` (f = true)
- OR check `membership_status == 'Member'` (b = true)
- If either true, apply promotion.

### Default Case
If all conditions false, apply 'No promotion'.

