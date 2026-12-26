# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
1. Verify all six facts (a-f) against the order data explicitly.
2. Evaluate conditions in the specified sequence (Condition 1 → Condition 2 → Condition 3), stopping at the first true condition.
3. Reconstruct condition structures using the task's explicit rules (one positive fact or AND/OR combinations).
4. Check if any condition is triggered by true facts, prioritizing logical combinations over isolated facts.
5. Apply the first true condition; only use default if all three conditions are definitively false.
6. Map the satisfied condition or default to its corresponding promotion option using the store's explicit condition-to-option mapping.

## Store Evidence
Use the observations recorded for this store to guide the choice.

### Fact-to-Condition Mapping
- **Condition 1 (Double points):** (a AND d) OR (b)
- **Condition 2 (CNY 20 off):** (c AND d) OR (f)
- **Condition 3 (Free shipping):** (e) OR (c AND e)

### Condition-to-Promotion Mapping
- Condition 1 → "Double points"
- Condition 2 → "CNY 20 off"
- Condition 3 → "Free shipping"
- Default → "No promotion"

> Always process conditions in the exact sequence they are defined. Consider all true facts when evaluating conditions.

### Observed Examples
- When (a=true AND d=true) OR (b=true): "Double points" (e.g., H14: b=true AND e=true triggers Double points before other conditions)
- When (c=true AND d=true) OR (f=true): "CNY 20 off" (e.g., H17: a=true, b=false, c=true, d=true, e=false, f=false → 'No promotion')
- When (e=true) OR (c=true AND e=true): "Free shipping" (e.g., H20: e=true AND f=true with c=true triggers Free shipping)
- Default applies when all conditions are false (e.g., H17).

## References
Consult a linked note when its description applies to the order.

[Condition Mapping Details](references/condition-mapping.md): Detailed explanation of how each condition combines facts and maps to promotions.


## File references/condition-mapping.md

```markdown
# Condition Mapping

## Condition Logic Breakdown

### Condition 1: (a AND d) OR b
- **Facts**: (First order (a) AND subtotal ≥ CNY 200 (d)) OR Membership status is "Member" (b)
- **Promotion**: Double points

### Condition 2: (c AND d) OR f
- **Facts**: (App-based order (c) AND subtotal ≥ CNY 200 (d)) OR Weekend order (f)
- **Promotion**: CNY 20 off

### Condition 3: e OR (c AND e)
- **Facts**: Store-brand item present (e) OR (App-based order (c) AND store-brand item present (e))
- **Promotion**: Free shipping

### Default
- All conditions false → No promotion

> Note: Conditions are evaluated in numerical order (1 → 2 → 3). Stop at the first true condition.
```

