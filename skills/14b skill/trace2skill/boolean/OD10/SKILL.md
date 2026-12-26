# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
1. Validate all six order facts (a-f) explicitly, including membership status (b) and order channel (c), even if they appear unrelated to the promotion.
2. Evaluate conditions strictly in the specified sequence (Condition 1 → Condition 2 → Condition 3), stopping at the first true condition.
3. For each condition, explicitly check if its requirements are met using the order facts.
4. When feedback indicates an error, re-express all facts in a table and re-evaluate conditions from scratch.
5. Cross-check each promotion's required conditions against the order's explicit facts.
6. If no conditions are satisfied, select the default promotion ('No promotion') without further assumptions.
7. Document reasoning steps (e.g., 'Saturday + CNY 218 subtotal → Condition 2 applies → CNY 20 off').

## Store Evidence
Use the observations recorded for this store to guide the choice.

### Condition Evaluation Order
- Always check conditions in the exact sequence provided (Condition 1 → Condition 2 → Condition 3), even if later conditions seem more relevant.
- Use a table to cross-reference each fact (a-f) with all conditions before making a decision.

### Condition Hierarchy Example
- Condition 1: (a AND c AND d) → 'Double points'
- Condition 2: (d AND f) OR (b OR e) → 'CNY 20 off'
- Condition 3: (f AND e) → 'Free shipping'
Default: 'No promotion'
Note: 'Regular customer' explicitly sets b = false.

| Order Fact                      | Potential Condition Mapping |
|----------------------------------|----------------------------|
| First-time purchase (a)          | May trigger Condition 1    |
| CNY 200+ subtotal (d)            | May trigger Condition 2    |
| Store-brand item (e)             | May trigger Condition 3    |
| Weekend order (f)                | May relate to Condition 2  |
| App placement (c)                | Not directly in conditions |
| Membership status (b)            | Not directly in conditions |

1. **Condition Validation**: Explicitly cross-check each condition's fact combination against the task's public rules (a-f). Avoid assuming relationships not explicitly defined.
2. **Default Priority**: If all three conditions are false, immediately select the default promotion ('No promotion') without considering other options.
3. **Fact Uniqueness**: Ensure each fact (a-f) is used exactly once across conditions. Do not reuse or combine facts outside the task's specified structure.

If all three promotion conditions are unmet, the default 'No promotion' applies. Example: When a=true, b=false, c=true, d=true, e=true, f=false (as in instance H01), the default was correctly selected after evaluating conditions in order.

Instance H03: When a= true (first order), b= true (Member), d= true (subtotal ≥ CNY 200), e= true (store-brand item), and f= true (weekend order), the correct promotion is 'CNY 20 off'. Note that c= false (Website channel) does not affect this condition.

**Example H08**: When prior_completed_orders=2 (disqualifying a), merchandise_subtotal=86 (disqualifying d), and product_brands=Third-party (disqualifying e), the default "No promotion" applied despite true facts for membership and order day.

Example condition structures:
- Condition 1: a AND d (first order with subtotal ≥ CNY 200)
- Condition 2: e OR f (store-brand item or weekend order)
- Condition 3: b AND c (Member status and app placement)
Default applies when all three conditions are false.

Example: When a=true (first order), d=true (subtotal ≥ CNY 200), e=true (store-brand item), and f=true (weekend), Condition 1 (a AND d) is true, so 'CNY 20 off' applies.

Example: When a=false (prior orders), b=true (Member), c=false (website), d=false (subtotal <200), e=true (store-brand item), f=true (Saturday), all three conditions are false, so 'No promotion' applies.

Example H18: When a=false (prior orders), d=false (subtotal <200), and f=false (order on Wednesday), all three conditions are false, so 'No promotion' applies.

## References
Consult a linked note when its description applies to the order.

[Condition Evaluation Examples](references/condition-evaluation.md): Detailed examples of how each fact maps to conditions and promotion options.
[classification-evidence.md](references/classification-evidence.md): Examples of condition evaluation workflows for edge cases.


## File references/classification-evidence.md

## Condition Evaluation Examples

### Example 1: Weekend + CNY 218 subtotal
- Fact: Saturday (f) + CNY 218 (d)
- Check Condition 2: 'd AND f' → True
- Apply 'CNY 20 off'

### Example 2: First-time + Store-brand item
- Fact: a (first-time) + e (store-brand)
- Check Condition 1: 'a AND c AND d' → True if CNY 200+ subtotal and app placement
- Apply 'Double points'

### Example 3: Default promotion
- No facts meet any condition → Apply 'No promotion'

## File references/condition-evaluation.md

## Condition Evaluation Examples

### Example 1: Order on Saturday (f = true)
- Condition 1: `f` (Saturday/Sunday) → 'Free shipping' applied immediately.

### Example 2: First order (a = true) + Member (b = true)
- Condition 2: `a AND b` → 'Double points' if no higher-priority condition is true.

### Example 3: Subtotal ≥ CNY 200 (d = true) + Store-brand item (e = true)
- Condition 3: `d AND e` → 'CNY 20 off' if no prior conditions are true.

