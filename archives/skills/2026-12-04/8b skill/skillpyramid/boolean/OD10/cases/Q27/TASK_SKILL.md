# Promotion Selection via Sequential Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the applicable promotion by evaluating customer order conditions in sequence and applying the first true condition's promotion. If all conditions are false, use the default promotion.

## Possible Strategies
1. Check if the customer has no prior orders (a) and is a member (b) → "CNY 20 off"
2. Check if the order includes a store-brand item (e) or was placed on a weekend (f) → "Free shipping"
3. Check if the subtotal meets the threshold (d) → "Double points"
4. Default to "No promotion" if all conditions are false

## Retrieved Lessons
- **od-od10-h03**: Apply "CNY 20 off" for new members (a AND b)
- **od-od10-h16**: Use subtotal threshold (d) as a condition
- **od-od10-h17**: Implement default fallback ("No promotion")
- **od-od10-h08**: Handle default case when a, b, and c are false

## Execution Checklist
1. **Check Condition 1**: Is the customer a new member with no prior orders (a = true) and a member (b = true)?  
   - If **true**, apply "CNY 20 off" (skip remaining checks)
2. **Check Condition 2**: Does the order include a store-brand item (e = true) or was placed on a weekend (f = true)?  
   - If **true**, apply "Free shipping" (skip remaining checks)
3. **Check Condition 3**: Is the subtotal ≥ CNY 200 (d = true)?  
   - If **true**, apply "Double points" (skip remaining checks)
4. **Default**: If all conditions are false, apply "No promotion"

## Cautions
- Conditions must be evaluated in the specified order (1 → 2 → 3)
- Ensure all six facts (a-f) are used exactly once across the three conditions
- Verify the default promotion is used only when all conditions fail
- The order channel (c) and day (f) are critical for condition 2
- Subtotal (d) must be checked after conditions involving membership and store-brand items

Current observations and environment feedback always override this skill.