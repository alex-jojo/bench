# Promotion Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion") based on structured conditions and order facts.

## Possible Strategies
Evaluate three ordered conditions using logical combinations of the six defined variables (a-f). Apply the first matching promotion or default if no conditions are met.

## Retrieved Lessons
- **sequential-promotion-evaluation**: Conditions are evaluated in sequence, with the first true condition determining the promotion.
- **OD-od01-h12**: If the order includes a store-brand item (`e`), apply "CNY 20 off". If not, check `d` AND `f` for "Free shipping".
- **OD-od01-h17**: If the customer is a member (`b`) and the subtotal is ≥ CNY 200 (`d`), apply "CNY 20 off".
- **OD-od01-h16**: If the order is the customer's first (`a`) and placed on a weekend (`f`), apply "CNY 20 off".

## Execution Checklist
1. **Parse Order Facts**:
   - a = prior_completed_orders = 0 → **True**
   - b = membership_status = "Member" → **True**
   - c = order_channel = "Website" → **False**
   - d = merchandise_subtotal_cny_before_discounts_excluding_shipping = 218 ≥ 200 → **True**
   - e = product_brands = "Third-party brands only" → **False**
   - f = order_day = "Saturday" → **True**

2. **Evaluate Conditions in Order**:
   - **Condition 1**: `e` (store-brand item) → **False** (e is false)
   - **Condition 2**: `d` AND `f` (subtotal ≥ 200 AND weekend) → **True** (d and f are true) → Apply **"Free shipping"**
   - **Condition 3**: `a` AND `b` (first order AND member) → **True** (a and b are true), but **not evaluated** since Condition 2 was true first.

3. **Apply Result**:
   - The first true condition (`d` AND `f`) triggers **"Free shipping"**.

## Cautions
- The exact order of conditions is critical. If conditions are reordered, the promotion outcome may change.
- Ensure that each of the six facts (a-f) is used exactly once across the three conditions.
- Verify that the default "No promotion" is only applied when all three conditions are false.

Current observations and environment feedback always override this skill.