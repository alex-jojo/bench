# Promotion Selection by Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on sequential condition evaluation of customer order data.

## Possible Strategies
Evaluate conditions in the specified order: 
1. Check if the customer has no prior orders (a) 
2. Verify membership status (b) 
3. Check for store-brand items (e) 
If none are true, apply the default "No promotion".

## Retrieved Lessons
- When a customer has no prior orders (a = true), apply "Double points" (from OD-od12-h10)
- Members (b = true) on weekends (f = true) get "CNY 20 off" (from OD-od12-h13)
- Store-brand items (e = true) on weekends (f = true) qualify for "Free shipping" (from OD-od12-h20)

## Execution Checklist
1. Check if the customer has no prior orders (fact a): 
   - Current order has 2 prior orders → a = false
2. Verify membership status (fact b): 
   - Status is "Regular customer" → b = false
3. Check for store-brand items (fact e): 
   - Products are third-party only → e = false
4. Evaluate all three conditions:
   - All conditions are false → apply default promotion

## Cautions
- Conditions must be evaluated in the exact order specified
- The default "No promotion" applies only if all conditions are false
- Ensure the order day (fact f) is checked for weekend status when relevant

Current observations and environment feedback always override this skill.