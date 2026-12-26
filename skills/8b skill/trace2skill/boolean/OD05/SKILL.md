# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Extract all six facts (a-f) from the order.
2. Evaluate conditions in sequence: **a → b → c → d → e → f**. Assign promotion based on the first true condition.
3. Cross-reference membership status (**b**) and product details (**e**) before finalizing the promotion.
4. Ensure all six facts are used exactly once across conditions.

## Store Evidence
Use the observations recorded for this store to guide the choice.

### Condition Evaluation Protocol
1. Evaluate conditions in strict sequence: **a → b → c → d → e → f**. The first true condition determines the promotion.
2. Verify 'prior_completed_orders' field directly for fact **a** (first order).
3. Confirm 'membership_status' field matches 'Member' exactly (case-sensitive). 'Regular customer' explicitly negates fact **b**.
4. Check product_brands field for store-brand items (**e**) and order_date against Saturday/Sunday for fact **f**.

### Condition-Promotion Mapping
- **a** (first order) → "Double points"
- **b** (Member) → "CNY 20 off"
- **c** (app order) → "Double points"
- **d** (subtotal ≥ CNY 200) → "CNY 20 off"
- **e** (store-brand item) → "Double points"
- **f** (weekend) → "Free shipping"

### Default
If all conditions are false, apply "No promotion".

## References
- [Condition Order Guide](references/condition-order.md): Detailed steps for sequential condition checking
- [Membership Verification](references/membership-check.md): Best practices for status field interpretation
- Condition Evaluation Guidance: Examples for complex condition combinations


## File references/condition-order.md

## Condition Evaluation Protocol
1. Create a boolean flag for each condition
2. Evaluate in order: a → b → c → d → e → f
3. Assign promotion based on first true condition
4. Use a decision matrix:
   | Condition | Promotion |
   |---|---|
   | a | Double points |
   | b | CNY 20 off |
   | c | Free shipping |
   | d | CNY 20 off |
   | e | Double points |
   | f | Free shipping |

## File references/membership-check.md

## Membership Status Verification
- Always check 'membership_status' field verbatim
- 'Member' = eligible for promotion b
- 'Regular customer' = fact b is false
- Use regex pattern matching: ^Member$

