# Promotion Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion label by evaluating ordered conditions using order facts (a-f) and applying the first true condition's promotion or defaulting to "No promotion".

## Possible Strategies
1. Evaluate conditions in order: (a AND b) → Double points, (c OR d) → CNY 20 off, (e OR f) → Free shipping.
2. If all conditions are false, default to "No promotion".

## Retrieved Lessons
- If (a AND b) is true, apply "Double points".
- If (c OR d) is true, apply "CNY 20 off".
- If (e OR f) is true, apply "Free shipping".
- If all conditions are false, use "No promotion" as the default.

## Execution Checklist
1. **Check (a AND b)**: 
   - a = false (prior orders = 2)
   - b = false (membership = "Regular customer")
   - Result: false
2. **Check (c OR d)**: 
   - c = true (order via app)
   - d = false (subtotal = 86 < 200)
   - Result: true → Apply "CNY 20 off"
3. **Check (e OR f)**: 
   - e = true (store-brand item)
   - f = true (Saturday order)
   - Result: true → Apply "Free shipping" (but this is secondary to earlier true conditions)

## Cautions
- Conditions may prioritize different fact combinations; ensure correct order evaluation.
- The default "No promotion" applies only if all conditions are false.
- Feedback ruling out specific labels (e.g., "Double points") confirms the first true condition's validity.

Current observations and environment feedback always override this skill.