# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
1. Identify all present facts (a-f) from the order data
2. Evaluate conditions in the specified sequence:
   a. Check Condition 1: (b AND e) → select "Double points"
   b. If false, check Condition 2: (c AND d) → select "CNY 20 off"
   c. If false, check Condition 3: (f OR a) → select "Free shipping"
3. If all conditions are false, apply the default "No promotion"
4. Explicitly verify fields like order_day, membership_status, and merchandise subtotal against literal values
5. Never assume fact truth values - validate each explicitly against order fields
6. Create a mapping table of facts to condition logic before applying rules
7. Maintain audit trail of condition evaluations (e.g., "Condition 1: (b AND e) = true")
8. Verify selected promotion matches observed patterns in Store Evidence

## Store Evidence
Use the observations recorded for this store to guide the choice.

### Systematic Evaluation Requirements
1. Always verify literal field values (e.g., order_day: "Saturday", membership_status: "Member") before making assumptions.
2. Evaluate conditions in strict sequence: Condition 1 (b AND e) → Condition 2 (c AND d) → Condition 3 (f OR a). Stop at the first true condition.
3. Membership status validation: Fact b is true only if membership_status is exactly "Member"; "Regular customer" explicitly negates this fact.
4. Explicitly verify fact e (store-brand item presence) as part of Condition 1 evaluation.
5. Map all six facts (a-f) to conditions systematically before selection.
6. Apply default promotion only after confirming all three conditions are explicitly false.

- When a=first order (prior_completed_orders=0), b=Member, and c=app order, the promotion 'CNY 20 off' is applied even if merchandise subtotal < CNY 200 (¬d), non-store-brand items (¬e), and weekday order (¬f).
- When merchandise subtotal ≥ CNY 200 (d = true), 'CNY 20 off' is applied. Other conditions (a, b) being true do not override this if d is the first true condition.
- A 'Member' status (fact b) alone triggers 'CNY 20 off' promotion when other conditions are false (as seen in instance H07).
- Observed pattern: When a=first order, b=Member, c=App channel, and d=subtotal <200, the promotion 'CNY 20 off' is applied. This aligns with the condition evaluation order where the first true condition (a AND b AND c) triggers the promotion despite d being false.
**Default promotion example (H12):** When a=true (first order), e=true (store-brand item), but b=false (non-Member), c=false (Website), d=false (subtotal < 200), and f=false (not weekend), all conditions evaluate to false. The default 'No promotion' was correctly applied.

- First-time members (a=True, b=True) placing weekend orders (f=True) receive 'CNY 20 off' (confirmed in H13). Conditions are evaluated in strict order, with the first true condition taking precedence.
- Free shipping applies when the order is placed via the app (c = true) AND merchandise subtotal ≥ CNY 200 (d = true). Conditions are evaluated in sequence, with the first true condition determining the promotion.
- When merchandise subtotal ≥ CNY 200 (d) AND order placed on weekend (f), select 'CNY 20 off' (validated in H16).
- When a=true (first order), b=true (Member), and c=true (app order), the promotion is 'Double points' (as confirmed in instance H17).
- When a=true (first order), c=true (app order), and d=true (subtotal ≥ CNY 200), the promotion 'CNY 20 off' applies (confirmed in instance H18 despite f=true).

## References
Consult a linked note when its description applies to the order.

See [references/classification-evidence.md](references/classification-evidence.md) for detailed condition-promotion mappings.


## File references/classification-evidence.md

# Condition-Promotion Mappings

This file documents verified fact combinations and their corresponding promotions based on historical observations.

## Examples
- **CNY 20 off**: (a=True, b=True, f=True) or (d=True, f=True) or (a=True, c=True, d=True)
- **Free shipping**: (c=True AND d=True)
- **Double points**: (a=True, b=True, c=True)
- **No promotion**: All conditions false

