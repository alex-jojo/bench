# Promotion Condition Priority Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion by evaluating conditions in priority order (a → d → f) and applying the first true condition's corresponding promotion. If all conditions fail, use the default "No promotion".

## Possible Strategies
1. Evaluate conditions in strict priority order: first order (a), subtotal ≥ CNY 200 (d), weekend purchase (f).
2. Use the first true condition to determine the promotion:
   - If `a` (first order) is true → Apply "Double points"
   - Else if `d` (subtotal ≥ CNY 200) is true → Apply "CNY 20 off"
   - Else if `f` (weekend purchase) is true → Apply "Free shipping"
   - Else → Default to "No promotion"
3. Ensure store-brand items (e) and app placement (c) are considered only if they modify promotion rules (e.g., "CNY 20 off" with app placement).

## Retrieved Lessons
- **od-od05-h15**: Prioritize conditions in a → d → f order. First-order customers (a) trigger "Double points" regardless of other conditions.
- **od-od05-h07**: Use condition-priority-evaluator to determine promotions, with "Double points" as the highest priority.
- **od-od05-h18**: "CNY 20 off" applies to d (subtotal ≥ CNY 200) but is overridden by a (first order).

## Execution Checklist
1. **Check condition a**: Is this the customer's first order?  
   - Yes → Apply "Double points" (skip other conditions).  
   - No → Proceed to check condition d.  
2. **Check condition d**: Is the subtotal ≥ CNY 200?  
   - Yes → Apply "CNY 20 off" (unless overridden by higher-priority conditions).  
   - No → Proceed to check condition f.  
3. **Check condition f**: Was the order placed on Saturday/Sunday?  
   - Yes → Apply "Free shipping" (unless overridden by higher-priority conditions).  
   - No → Default to "No promotion".  
4. **Verify store-brand item (e)**: If applicable, confirm it does not override condition-priority logic (e.g., "Free shipping" for d with e).  

## Cautions
- **Condition priority is strict**: a > d > f. Even if d or f are true, a takes precedence.
- **Default fallback**: Only use "No promotion" if all conditions (a, d, f) are false.
- **Store-brand items (e)**: Not part of the three conditions but may modify promotions (e.g., "Free shipping" for d with e). Ensure these are handled in downstream logic.
- **Membership status (b)**: Irrelevant to this evaluation as it is not part of the three conditions.

Current observations and environment feedback always override this skill.