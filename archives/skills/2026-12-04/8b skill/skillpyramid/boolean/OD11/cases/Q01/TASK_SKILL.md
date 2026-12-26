# Promotion Evaluation Schema

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the correct promotion based on the evaluation of ordered conditions, prioritizing the first true condition and defaulting to "No promotion" if none apply.

## Possible Strategies
1. Evaluate conditions in the order: **a (first order)** > **d (subtotal ≥200)** > **f (weekend)**.
2. Map the first true condition to its corresponding promotion:
   - **a** → "Double points"
   - **d** → "CNY 20 off"
   - **f** → "Free shipping"
3. If all conditions are false, apply the default "No promotion".

## Retrieved Lessons
- **od-od11-h02**: Prioritize "Double points" for first orders (a) and member status (b).
- **od-od11-h17**: Use "CNY 20 off" when subtotal meets the threshold (d).
- **od-od11-h07**: Apply "Free shipping" for weekend orders (f) with store-brand items (e).
- **condition-order-prioritization-schema**: Ensure conditions are evaluated in strict order, with a clear default fallback.

## Execution Checklist
1. **Check if the order is a first order (a):**  
   - `prior_completed_orders == 0` → **True**  
   - If true, select "Double points" and stop evaluation.

2. **If a is false, check subtotal ≥ CNY 200 (d):**  
   - `merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200` → **True**  
   - If true, select "CNY 20 off" and stop evaluation.

3. **If d is false, check weekend placement (f):**  
   - `order_day == "Saturday"` → **True**  
   - If true, select "Free shipping" and stop evaluation.

4. **If all conditions (a, d, f) are false, apply default:**  
   - Select "No promotion".

## Cautions
- **Condition order is critical**: Evaluate a first, then d, then f. Do not skip or reorder.
- **Default only applies when all conditions are false**: Ensure no condition is overlooked.
- **Avoid conflicts**: Confirm that no other conditions (e.g., store-brand items) override the prioritized order.
- **Feedback validation**: If "Free shipping" is invalid, re-evaluate conditions to ensure no conflicting facts (e.g., c or d) are true.

Current observations and environment feedback always override this skill.