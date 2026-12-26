# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
1. Evaluate conditions in the specified order (Condition 1 → Condition 2 → Condition 3), applying the first true condition.
2. Map order facts (a-f) to conditions systematically: Check if facts satisfy condition syntax (single fact or logical combinations).
3. Validate all relevant facts (including membership status) against each condition before proceeding to the next.
4. For each condition, explicitly confirm its truth value (e.g., "Is d true? Is c true?").
5. Select the first true condition's corresponding promotion. If all conditions are false, apply the default option.
6. When feedback indicates an error, restart the evaluation process from step 1.

## Store Evidence
Use the observations recorded for this store to guide the choice.

### Critical Evaluation Order
- Always evaluate conditions 1→3 sequentially, applying the first true condition.
- Map each fact (a-f) to the three conditions explicitly before selection.
- Validate assumptions against feedback by rechecking all condition logic when errors occur.

Condition mappings:
- Condition 1: (d AND e) → "Free shipping"
- Condition 2: (b AND c) → "Double points"
- Condition 3: (a OR f) → "CNY 20 off"
Default: "No promotion" if all conditions fail.

Each of the six facts (a-f) is used exactly once across the three conditions. Verify fact definitions: 'Member' (b) vs. 'Regular customer', and 'store-brand item' (e) vs. third-party items.

### Verified Examples
- H01: (c AND e) true with d=false → Condition 1 false, Condition 2 (b=false) false, Condition 3 (a OR f) true → "CNY 20 off"
- H03: d=true AND e=true → Condition 1 true → "Free shipping"
- H14: d=true AND e=true → Condition 1 true → "Free shipping"
- H18: b=true AND f=true → Condition 1 (d=false) false, Condition 2 (c=false) false, Condition 3 (f=true) → "CNY 20 off"

## References
Consult a linked note when its description applies to the order.

[Condition Evaluation Order](references/condition-evaluation.md): Detailed steps for sequential condition checking and fact validation.
[Condition Mapping Guide](references/condition-mapping.md) - How to systematically link order facts to promotion conditions.
[Condition Evaluation Examples](references/classification-evidence.md) - For detailed rule application examples


## File references/classification-evidence.md

```markdown
## Condition Evaluation Examples

### Example 1: Double points
**Order fields**: b=true, c=true, a=false, d=false, e=false, f=false
**Evaluation**: Condition 1 (d AND e) false → Condition 2 (b AND c) true → Apply "Double points".

### Example 2: CNY 20 off
**Order fields**: a=true, f=false, d=false, e=true, b=false, c=false
**Evaluation**: Condition 1 (d AND e) false → Condition 2 (b AND c) false → Condition 3 (a OR f) true → Apply "CNY 20 off".

### Example 3: Free shipping
**Order fields**: d=true, e=true, a=false, f=false, b=false, c=false
**Evaluation**: Condition 1 (d AND e) true → Apply "Free shipping".

### Default Case
**Order fields**: a=false, b=false, c=false, d=false, e=false, f=false
**Evaluation**: All conditions false → Apply default "No promotion".
```

## File references/condition-evaluation.md

## Condition Evaluation Workflow
1. **First Condition Check**: Verify if (d AND e) is true (subtotal ≥ CNY200 AND store-brand item). If true, apply 'Free shipping'.
2. **Second Condition Check**: Check if (b AND c) is true (Member AND app order). If true, apply 'Double points'.
3. **Third Condition Check**: Confirm if (a OR f) is true (first order OR weekend order). If true, apply 'CNY 20 off'.
4. **Default**: If all conditions fail, apply 'No promotion'.

**Critical**: Always evaluate conditions in this exact sequence. Never assume fact mappings without explicit verification.

## File references/condition-mapping.md

```markdown
# Condition Mapping Guide

## Fact-to-Condition Relationships

**Fact e (store-brand item)** → Triggers 'Free shipping' if Condition 1 is true
**Fact d (subtotal ≥ CNY200)** → Often combined with other facts in conditions
**Fact f (weekend order)** → Typically appears in secondary conditions

## Evaluation Workflow
1. Check if any single fact matches a condition
2. Evaluate AND/OR combinations in the specified order
3. Only apply default if all conditions are explicitly false
```

