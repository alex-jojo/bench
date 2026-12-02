# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Parse order to extract all six facts (a-f) and confirm numerical thresholds.
2. Evaluate conditions in sequence: a → b → c → d → e → f. Stop at first true condition.
3. Apply mapped promotion for first true condition; default to 'No promotion' if all false.
4. Store-brand items (e) override other conditions for 'Double points'. Membership (b) ensures 'Free shipping' when conditions fail.
5. Cross-verify fields (e.g., 'order_channel': 'Website' invalidates fact c) against order text.

## Store Evidence
Use the observations recorded for this store to guide the choice.

### Fact Verification & Condition Priority
1. **Exact evaluation order**: a → b → c → d → e → f. First true condition determines promotion.
2. **Field verification**: Confirm `prior_completed_orders` == 0 (a), `membership_status` == "Member" (b), `order_channel` == "App" (c), subtotal ≥ CNY 200 (d), `product_brands` include store-brand (e), or order day is weekend (f).
3. **Priority rules**: Store-brand items (e) override other conditions for 'Double points'. Membership (b) ensures 'Free shipping' when conditions fail. Weekends (f) trigger 'Free shipping' directly if unmet.
4. **Numerical checks**: Verify subtotal amounts explicitly (e.g., ≥ CNY 200). 'Regular customer' explicitly negates 'Member' eligibility.

## References
Consult a linked note when its description applies to the order.

Condition Mapping
[Condition Precedence](references/condition-precedence.md)
[Numerical Thresholds](references/numerical-thresholds.md)
[Membership Definitions](references/membership-definitions.md)
Weekend Promotions
classification-evidence.md


## File references/condition-precedence.md

### Condition Precedence Guide
1. Check condition (a) first (first order)
2. Check (b) next (membership status)
3. Check (c) then (d) for app usage and subtotal
4. Check (e) or (f) for store-brand items or weekend orders
5. Always use the first true condition; skip subsequent checks
6. Verify all six facts explicitly before applying logic

## File references/membership-definitions.md

## Membership Definitions
- 'Member' status is a positive fact (b). 'Regular customer' explicitly negates it.
- Always check for 'Regular customer' before applying 'Member' conditions to avoid false eligibility.

## File references/numerical-thresholds.md

## Numerical Thresholds
Always extract the exact subtotal value (e.g., CNY 86) and compare it directly to promotion thresholds (e.g., CNY 200). Use explicit comparisons (>=, ==) to avoid assumptions.

