# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
1. Evaluate the three ordered conditions sequentially using the facts a-f. Check if any condition is true.
2. Apply the first true condition's corresponding promotion.
3. If all conditions are false, explicitly select the default 'No promotion'.
4. Use Store Evidence examples to resolve ambiguities in condition interpretation.

### Step-by-Step Validation
1. List all applicable facts (a-f) from the order.
2. Check each condition in the predefined sequence (Condition 1 → 2 → 3 → default). Stop at the first true condition.
3. Map facts to conditions explicitly (e.g., "Saturday order" → condition 3 → "Free shipping").

## Store Evidence
Use the observations recorded for this store to guide the choice.

### Fact Verification Checklist
- [ ] Confirm 'a' (first order) by checking prior order count
- [ ] Validate 'b' (Membership status) ensuring 'Regular customer' is explicitly excluded
- [ ] Verify 'c' (app placement) against order channel details
- [ ] Check 'd' (CNY 200 subtotal) before discounts and excluding shipping
- [ ] Confirm 'e' (store-brand item) via product catalog data
- [ ] Validate 'f' (weekend order) using precise date/time stamps

**Critical Order Fact Check**: Always verify if the merchandise subtotal (d) is ≥200 CNY before assuming membership status (b) or first-order (a) conditions take precedence. Explicit numerical thresholds override assumptions about membership importance.

Facts and Promotion Mappings:
- Condition 1: (a AND b) → "Double points"
- Condition 2: (c AND d) → "CNY 20 off"
- Condition 3: (e OR f) → "Free shipping"
Default: "No promotion"

- Always explicitly verify the order_channel field (e.g., 'Website' vs. 'app') against condition requirements
- Map facts to conditions systematically:
  - Fact 'c' (app order) → conditions requiring app placement
  - Fact 'f' (weekend order) → weekend-specific conditions (Condition 3)

- 'CNY 20 off' applies when both d (subtotal ≥200 CNY) and c (app purchase) are true, as validated in instance H13
- When a (first order) AND b (Member) are true, select 'Double points'
**Example H05**: 'Free shipping' was correct for an order with:
- a (first order)
- d (CNY 218 subtotal)
- f (Saturday placement)
Conditions b, c, e were irrelevant here. Always prioritize the first true condition in sequence.
When a=true (first order), d=true (subtotal ≥200 CNY), and e=false (no store-brand item), the promotion 'Double points' is applied. Note that b=false (Regular customer) and f=false (non-weekend order) in this confirmed case.
Example: When a=false (prior orders exist), b=false (Regular customer), c=false (Website), d=true (but not in active conditions), e=false, f=false, the default 'No promotion' applies. All three conditions must be explicitly false for the default to trigger.
- When c=true (app) and f=true (weekend), select 'Double points' (H11). Conditions must be evaluated in strict order, using the first true match.
- When a=true (first order), b=true (Member), c=true (app), and e=true (store-brand item), select 'Double points' (H12). Other facts (d, f) being false do not override this condition.
- When d=true (subtotal ≥ CNY 200) and c=true (app), select 'CNY 20 off' (H13). Verify conditions in order and select the first matching promotion.
- When a=true (first order) AND d=true (subtotal ≥ CNY 200), select 'CNY 20 off' (H14).
- When all facts (a-f) are false, apply default 'No promotion' (H19).

## References
Consult a linked note when its description applies to the order.

[Condition Mapping Guide](references/condition-mapping.md): Detailed alignment of facts to promotion evaluation criteria
[Condition Evaluation Order](references/condition-evaluation.md): Detailed examples of how to apply the three conditions in sequence, with emphasis on subtotal checks.


## File references/condition-evaluation.md

```markdown
# Condition Evaluation Guide

## Priority Order
1. **(a AND b)** → 'Double points'
   - Example: First order with Member status (a AND b)
2. **(c AND d)** → 'CNY 20 off'
   - Example: App purchase with subtotal ≥200 CNY (c AND d)
3. **(e OR f)** → 'Free shipping'
   - Example: Store-brand item or weekend order (e OR f)

## Validation Checklist
- Always check conditions in this exact sequence
- Cross-reference each fact (a-f) with the conditions
- If multiple conditions are true, only the first in sequence applies
- Ensure each fact is used exactly once across conditions
```

## File references/condition-mapping.md

## Condition Fact Mapping

Promotion conditions must be evaluated using these fact mappings:

- Condition 1: (a AND b) → 'Double points'
- Condition 2: (c AND d) → 'CNY 20 off'
- Condition 3: (e OR f) → 'Free shipping'

Each condition combines specific facts as per store rules. Always evaluate conditions in order and apply the first matching promotion. Ensure each fact is used exactly once across conditions.

