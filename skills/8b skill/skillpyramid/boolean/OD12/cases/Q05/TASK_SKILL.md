# Promotion Selection by Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the promotion based on the order conditions, applying the first true condition in the ordered list.

## Possible Strategies
Evaluate the three ordered conditions in sequence. If any condition is met, apply the corresponding promotion. If none are met, default to "No promotion".

## Retrieved Lessons
- Use the store-brand item (e) and weekend (f) for "Free shipping" when both are true.
- Apply "CNY 20 off" if membership (b) and weekend (f) are true.
- Use "Double points" for first-time orders (a).

## Execution Checklist
1. **Check if the order includes a store-brand item (e) and was placed on a weekend (f):**  
   - If true, apply **"Free shipping"**.
2. **If the above is false, check if the customer is a member (b) and the order was placed on a weekend (f):**  
   - If true, apply **"CNY 20 off"**.
3. **If the above are false, check if the customer placed the order through the app (c):**  
   - If true, apply **"CNY 20 off"** (based on skill OD-od12-h13).
4. **If all conditions are false, default to "No promotion".**

## Cautions
- Conditions must be evaluated in the specified order.
- Ensure the first true condition is applied without overriding subsequent conditions.
- Verify the correct mapping of facts to promotions based on the shared task structure.

Current observations and environment feedback always override this skill.