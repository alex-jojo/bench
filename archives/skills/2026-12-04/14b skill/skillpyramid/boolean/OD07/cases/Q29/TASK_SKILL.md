# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion from four options based on six unique order facts and three ordered conditions.

## Possible Strategies
Sequentially evaluate three conditions using assigned facts, applying the first true condition or default if none match. Each of the six facts is used exactly once across conditions.

## Retrieved Lessons
- **promotion-evaluation-logic**: Sequential condition evaluation with unique fact assignment.
- **OD-od07-h09**: Weekend orders (f) trigger "CNY 20 off" if Condition 3 is (e OR f).
- **OD-od07-h18**: "Free shipping" applies if b (Member) AND d (subtotal ≥200).

## Execution Checklist
1. Map order facts to condition components:
   - a = prior_completed_orders = 0 → **True**
   - b = membership_status = "Regular customer" → **False**
   - c = order_channel = "Website" → **False**
   - d = merchandise_subtotal ≥ 200 → **True**
   - e = product_brands = "Includes a store-brand item" → **True**
   - f = order_day = "Saturday" → **True**

2. Evaluate conditions in order:
   - **Condition 1**: a AND b → (True AND False) = **False**
   - **Condition 2**: c AND d → (False AND True) = **False**
   - **Condition 3**: e OR f → (True OR True) = **True**

3. Apply promotion from first true condition:
   - Condition 3 (e OR f) → **"CNY 20 off"**

4. If all conditions false, apply default: **"No promotion"**

## Cautions
- Ensure each fact is used exactly once across conditions.
- Default only applies if all three conditions are false.
- Order of condition evaluation is critical for correct promotion selection.

Current observations and environment feedback always override this skill.