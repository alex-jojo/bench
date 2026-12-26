---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Read the order and identify which of the six facts (a-f) apply.
2. Verify order_channel field explicitly (e.g., 'app' vs 'Website') to confirm fact c.
3. Evaluate conditions in exact order (a → b → c → d → e → f) and select the first true condition's promotion.
4. Apply condition syntax rules: use single facts (e.g., 'a') or combinations (e.g., 'd AND f').
5. Only default to 'No promotion' after explicitly validating all conditions and confirming no prior conditions were true.

## Store Evidence
Use the observations recorded for this store to guide the choice.

### Condition Evaluation
1. Check conditions in this exact order: **a → b → c → d → e → f**; the first true condition determines the promotion.
2. Verify numerical thresholds (e.g., subtotal ≥ CNY 200) against raw order data.
3. Confirm categorical fields (e.g., order_day, membership_status) match exact labels.
4. Membership status 'Member' (fact b) is distinct from 'Regular customer' (which negates fact b). Explicitly verify these fields.
5. Promotions are tied to specific fact combinations, not individual facts. Validate the exact condition-fact mapping.

### Critical Verification Steps
1. **Order Day Check**: Explicitly confirm fact f (Saturday/Sunday) by verifying the order_day field. Do not infer from context.
2. **Numerical Fields**: Validate exact values for 'prior_completed_orders' and subtotal. Even minor misinterpretations cause logic errors.
3. **Default Enforcement**: If all conditions (a-f) are false, strictly select 'No promotion' as the final fallback.

### Promotion Mapping
- Fact a → 'Double points'
- Fact b → 'CNY 20 off'
- Fact f → 'Free shipping'
- Default → 'No promotion'

## References
Consult a linked note when its description applies to the order.
