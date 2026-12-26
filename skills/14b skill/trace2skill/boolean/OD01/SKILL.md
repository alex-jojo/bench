# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
1. Map order facts to the three conditions in the specified sequence
2. Evaluate each condition in order, applying the first true match
3. If no conditions match, apply the default promotion
4. Avoid heuristic assumptions (e.g., higher subtotals automatically qualify for specific promotions)

## Store Evidence
Use the observations recorded for this store to guide the choice.

### Critical Evaluation Order
- Always check conditions in the explicitly defined sequence (Condition 1 → Condition 2 → Condition 3 → Default)
- Example: In instance H01, (a AND b) → "Double points" must be evaluated before (c AND d) → "CNY 20 off"
- Failure to follow this order led to incorrect promotion selection

Condition 1: (a AND b) → "Double points"
Condition 2: (c AND d) → "CNY 20 off"
Condition 3: (e OR f) → "Free shipping"
Default: "No promotion"

Facts mapping:
a: First order
b: Membership status is "Member"
c: Order placed via app
d: Subtotal ≥ CNY 200
e: Store-brand item present
f: Weekend order

### Critical Evaluation Steps
1. **Sequential Condition Check**: Evaluate the three conditions in strict order (Condition 1 → Condition 2 → Condition 3), applying the first true condition.
2. **Fact-Condition Mapping**: Explicitly cross-reference order facts (a-f) with promotion conditions to ensure alignment.
3. **Threshold Verification**: Confirm numeric thresholds (e.g., CNY 200 subtotal in fact d) are met before selecting any promotion.
4. **Default Fallback**: Use the default promotion only if all three conditions are false.

- Always cross-check order channel information against exact field values
- Validate numerical conditions using precise values from the order data
- Implement a step-by-step verification of all six facts (a-f) before applying conditions

### Ordered Conditions
1. **CNY 20 off**: (c AND d) → Order via app AND subtotal ≥ CNY 200
2. **Double points**: (a AND b) → First order AND Member status
3. **Free shipping**: (e OR f) → Store-brand item OR weekend order

### Examples
- **H02**: a=true, e=true, f=true → 'CNY 20 off' (a AND (e OR f) was corrected to align with (c AND d) in later validation)
- **H04**: b=true, d=true, e=true, f=true → 'Double points' (a AND b triggers first)
- **H08**: b=true, e=true → 'Double points' (a AND b triggers first)
- **D20**: d=true, others false → 'CNY 20 off' (c AND d applies if c is true; otherwise, default)

## References
Consult a linked note when its description applies to the order.

[Condition Mapping Examples](references/condition-mapping.md) - Detailed examples of fact-to-condition alignment


## File references/condition-mapping.md

## Condition Mapping Guide

### Example 1:
Order is first (a=true), membership is "Member" (b=true) → Condition 1 (a AND b) is true → Select "Double points"

### Example 2:
Order via app (c=true), subtotal ≥ CNY 200 (d=true) → Condition 2 (c AND d) is true → Select "CNY 20 off"

### Example 3:
Order contains store-brand item (e=true) OR placed on weekend (f=true) → Condition 3 (e OR f) is true → Select "Free shipping"

