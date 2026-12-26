# Promotion Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion based on order conditions and evaluation priority.

## Possible Strategies
Evaluate conditions in the order a → b → c → d → e → f. Apply the promotion from the first true condition. If all conditions are false, apply "No promotion".

## Retrieved Lessons
- If the first true condition is a (first order), apply "CNY 20 off" (OD-od07-h17)
- If the first true condition is b (membership) or c (app), apply "CNY 20 off" (od07-h09)
- If the first true condition is d (subtotal ≥200), apply "CNY 20 off" (CNY-20-off-promotion)
- If the first true condition is e (store-brand item), apply "CNY 20 off" (OD-od07-h04)
- If the first true condition is b (membership) and f (weekend), apply "Double points" (OD-od07-h11)

## Execution Checklist
1. Check if a (first order) is true:
   - If true, apply "CNY 20 off"
   - If false, proceed to next condition
2. Check if b (membership) is true:
   - If true, apply "CNY 20 off"
   - If false, proceed to next condition
3. Check if c (app) is true:
   - If true, apply "CNY 20 off"
   - If false, proceed to next condition
4. Check if d (subtotal ≥200) is true:
   - If true, apply "CNY 20 off"
   - If false, proceed to next condition
5. Check if e (store-brand item) is true:
   - If true, apply "CNY 20 off"
   - If false, proceed to next condition
6. Check if f (weekend) is true:
   - If true, apply "Free shipping" (if applicable)
   - If false, apply "No promotion"
7. If all conditions are false, apply "No promotion"

## Cautions
- Conditions must be evaluated in the specified order (a → b → c → d → e → f)
- Multiple conditions may be true, but only the first one applies
- "Double points" only applies if b and f are both true and b is the first true condition
- "Free shipping" is not explicitly mentioned in conditions but may apply if f is true and no higher priority condition is met
Current observations and environment feedback always override this skill.