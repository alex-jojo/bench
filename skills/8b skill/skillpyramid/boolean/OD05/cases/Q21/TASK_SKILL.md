# Promotion Selection Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on the first true condition from a prioritized list of order attributes.

## Possible Strategies
1. Evaluate conditions in the specified order: 
   - First check if the order was placed via the app (c)
   - Then check if the subtotal meets the threshold (d)
   - Finally check if the order was placed on a weekend (f)
2. Apply the promotion associated with the first true condition
3. Use "No promotion" as default if all conditions are false

## Retrieved Lessons
- When an order is placed through the app (c) and meets the subtotal threshold (d), "Double points" is the most likely promotion if c is the first true condition
- Feedback ruling out "CNY 20 off" indicates the correct promotion must come from the first true condition among the evaluated facts
- Weekend orders (f) may trigger "Free shipping" but only if they are the first true condition

## Execution Checklist
- Verify order was placed via the app (c) - True
- Check subtotal meets CNY 200 threshold (d) - True
- Confirm order day is Saturday (f) - True
- Apply promotion associated with the first true condition (app usage)
- Confirm "CNY 20 off" is invalid based on feedback

## Cautions
- Condition priority order is critical - app usage (c) takes precedence over subtotal (d) and weekend (f)
- Ensure the three conditions are correctly identified from the six facts (a-f)
- "No promotion" should only be used if all conditions are explicitly false

Current observations and environment feedback always override this skill.