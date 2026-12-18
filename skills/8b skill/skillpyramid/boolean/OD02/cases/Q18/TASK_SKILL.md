# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on ordered conditions and default rules.

## Possible Strategies
Evaluate conditions in sequence: first check if (a AND b AND c), then (e OR f), then d. Apply the first true condition's promotion. If none are met, use the default.

## Retrieved Lessons
- Use condition evaluation order: (a AND b AND c) > (e OR f) > d
- "Double points" applies when a, b, c are true
- "Free shipping" applies when e or f are true
- "CNY 20 off" applies when d is true
- "No promotion" is the default if all conditions fail

## Execution Checklist
1. Check if (a AND b AND c) is true:
   - a = prior_completed_orders == 0 (true)
   - b = membership_status == "Member" (true)
   - c = order_channel == "App" (true)
   - All three are true → Apply "Double points"

2. If first condition fails, check (e OR f):
   - e = product_brands includes store-brand (true)
   - f = order_day is weekend (false)
   - e is true → Apply "Free shipping" (but first condition already triggered)

3. If second condition fails, check d:
   - d = subtotal ≥200 (false)
   - Apply "CNY 20 off" if true

4. If all conditions fail, apply "No promotion"

## Cautions
- Conditions must be evaluated in strict order
- Ensure all six facts (a, b, c, d, e, f) are used exactly once
- Do not apply "Free shipping" if a, b, c are true
- Verify feedback rules out invalid options like "CNY 20 off" when conditions aren't met

Current observations and environment feedback always override this skill.