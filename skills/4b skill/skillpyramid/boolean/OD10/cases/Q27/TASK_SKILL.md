# Promotion Sequential Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate promotions based on sequential conditions using a shared framework to ensure all six facts are used exactly once.

## Possible Strategies
Check conditions in order of priority: first-order status (a), member-store-brand combo (b and e), and weekend/app/subtotal triggers (f, c, d). Apply the first true condition or default.

## Retrieved Lessons
- **OD-od10-h10**: Sequential condition evaluation with all six facts.
- **OD-od10-h15**: Member-first-order logic.
- **od-od10-h03**: Condition-based promotion hierarchy.

## Execution Checklist
1. **Check first-order status (a)**: Is `prior_completed_orders` zero?  
   - Yes (a = true).  
2. **Check member (b) and store-brand (e)**: Are both `membership_status` "Member" and `product_brands` "Includes a store-brand item"?  
   - Yes (b = true, e = true).  
3. **Check if condition 1 (a AND b) is true**:  
   - True → Apply **"Double points"**.  

   If false, proceed to next condition:  
4. **Check subtotal (d) ≥ 200 and store-brand (e)**:  
   - Subtotal = 86 (d = false) → Condition false.  
5. **Check app (c) and weekend (f)**:  
   - Order channel = "Website" (c = false), day = "Wednesday" (f = false) → Condition false.  

   All conditions false → Apply **"No promotion"**.

## Cautions
- Ensure all six facts (a, b, c, d, e, f) are used exactly once across conditions.  
- Prioritize condition evaluation in the specified order.  
- Current observations and environment feedback always override this skill.