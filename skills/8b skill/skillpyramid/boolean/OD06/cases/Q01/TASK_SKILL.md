# Promotion Selection via Ordered Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion by evaluating three ordered conditions using the order's facts (a-f) and selecting the first true condition's mapped label, defaulting to "No promotion" if none apply.

## Possible Strategies
1. **Identify Conditions**: The three conditions use unique combinations of the six facts (a-f). Based on the order's data:
   - **Condition 1**: (a AND b) → "Double points" (first-time member)
   - **Condition 2**: (c AND d) → "CNY 20 off" (app + subtotal ≥200)
   - **Condition 3**: (e OR f) → "Free shipping" (store-brand or weekend)
2. **Evaluate Order**: Check conditions in sequence. The first true condition determines the promotion.
3. **Default Handling**: If all conditions are false, apply "No promotion".

## Retrieved Lessons
- **OD-od06-h11**: When a (first-time) and b (member) are true, "Double points" is prioritized over other promotions.
- **OD-od06-h18**: "Free shipping" (likely tied to e OR f) is ruled out when e and f are false, even if d is true.
- **promotion-selection-condition-order**: Conditions must use each fact exactly once, and the first true condition determines the outcome.

## Execution Checklist
1. **Check Facts**:
   - a = true (prior_completed_orders = 0)
   - b = true (membership_status = "Member")
   - c = false (order_channel = "Website")
   - d = true (subtotal = 218 CNY)
   - e = false (product_brands = "Third-party brands only")
   - f = true (order_day = "Saturday")
2. **Evaluate Conditions in Order**:
   - **Condition 1**: (a AND b) → true → Apply "Double points".
   - If false, proceed to Condition 2: (c AND d) → false (c = false).
   - If false, proceed to Condition 3: (e OR f) → true (f = true) → Apply "Free shipping".
   - If all false, default to "No promotion".
3. **Select Promotion**:
   - Since (a AND b) is true, the promotion is **"Double points"**.

## Cautions
- **Condition Order**: The evaluation order is critical but not explicitly defined in the task. Prioritize conditions based on retrieved insights (e.g., a AND b > d > e/f).
- **Feedback Ambiguity**: "CNY 20 off" and "Free shipping" may be ruled out based on historical feedback, even if their conditions are met.
- **Default Fallback**: Only use "No promotion" if all conditions are false, which is unlikely here due to a, b, and f being true.

Current observations and environment feedback always override this skill.