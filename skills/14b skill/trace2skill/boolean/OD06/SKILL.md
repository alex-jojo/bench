# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
1. Map all order facts to the condition order rules above
2. Evaluate conditions sequentially, stopping at the first true condition:
   - Verify (a AND d) for "Double points"
   - Verify (c AND e) for "CNY 20 off"
   - Verify (f OR (d AND e)) for "Free shipping"
3. Cross-check selected promotion against the condition's fact requirements
4. If no conditions match, apply the default promotion "No promotion"

Verify all six facts (a-f) against the three conditions in order. Apply the first true condition; if none are true, select the default. Never assume the default applies without explicit verification.

## Store Evidence
Use the observations recorded for this store to guide the choice.

### Condition Order Rules
1. Condition 1: (a AND d) → "Double points"
2. Condition 2: (c AND e) → "CNY 20 off"
3. Condition 3: (f OR (d AND e)) → "Free shipping"
Default: "No promotion"

### Boolean Fact Mapping
- **a**: First order (check 'prior completed orders' field)
- **b**: Membership is 'Member' (✓ if 'Regular customer')
- **c**: Order placed via app (check 'order_channel' field)
- **d**: Subtotal ≥ CNY 200 (calculate pre-discount subtotal)
- **e**: Contains store-brand item (scan product codes)
- **f**: Weekend order (check 'order date' field)

### Fact-to-Condition Mapping
- a → Condition 1
- d → Conditions 1,3
- c → Condition 2
- e → Conditions 2,3
- f → Condition 3

**Critical Example (H19):** Even if d (subtotal ≥ CNY 200) appears relevant, prioritize earlier conditions. In this case, a AND d was true and should have triggered "Double points" before evaluating other conditions.

Key findings from H10:
- Always cross-check all required facts for each condition
- Prioritize explicit numerical thresholds like CNY 200
- Avoid assumptions about condition sequence without explicit validation

Always cross-check fact e by explicitly reading the 'product_brands' field. Orders stating 'Third-party brands only' negate this fact.

- Example: When both c (app order) and e (store-brand item) are true, select 'CNY 20 off' (Condition 2).
- Example: When (d=merchandise subtotal ≥ CNY 200) AND (e=store-brand item), select 'Free shipping' (Condition 3).
- Example: When all conditions are unmet (e.g., a AND c false, d OR e false, f false), select the default promotion (H04).
- **Default Rule**: When no conditions are satisfied (e.g., prior orders > 0, subtotal < 200, no store-brand items), always select 'No promotion' as the fallback.
- Prioritize conditions with higher business impact (e.g., subtotal thresholds) during evaluation to quickly resolve promotions like 'Free shipping' when d is true.

## References
Consult a linked note when its description applies to the order.

[Condition Mapping Examples](references/condition-examples.md) - Detailed scenarios for each condition combination
[Condition Evaluation Workflow](references/condition-evaluation.md) - Detailed steps for mapping facts to conditions and evaluating logical dependencies


## File references/condition-evaluation.md

# Condition Evaluation Workflow
## Boolean Fact Mapping
- **a**: First order (check 'prior completed orders' field)
- **b**: Membership is 'Member' (¬b if 'Regular customer')
- **c**: Order placed via app (check 'order_channel' field)
- **d**: Subtotal ≥ CNY 200 (calculate pre-discount subtotal)
- **e**: Contains store-brand item (scan product codes)
- **f**: Weekend order (check 'order date' field)

## Evaluation Sequence
1. Evaluate conditions in strict order (Condition 1 → 2 → 3)
2. Use the first true condition; skip remaining conditions
3. If no conditions are true, apply the default promotion

## Fact Coverage Verification
- All six facts (a-f) must be used exactly once across conditions

## File references/condition-examples.md

# Condition Mapping Examples

## Example 1: Double points
Order: a=true, d=true → Condition 1 applies

## Example 2: CNY 20 off
Order: c=true, e=true → Condition 2 applies

## Example 3: Free shipping
Order: f=true → Condition 3 applies

## Example 4: Default Case
Order: a=false, c=false, d=false, e=false, f=false → "No promotion"

