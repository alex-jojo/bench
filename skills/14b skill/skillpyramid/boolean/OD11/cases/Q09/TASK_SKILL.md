# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Trigger the correct promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion") based on a customer's order facts (a-f) and predefined condition prioritization.

## Possible Strategies
1. Check conditions in fixed order: 
   - First condition: e (store-brand item)
   - Second condition: c AND d (app + subtotal ≥200)
   - Third condition: a AND b AND f (first order + member + weekend)
2. Apply the first true condition's associated promotion
3. Use default "No promotion" if all conditions fail

## Retrieved Lessons
- **OD-od11-h05**: "CNY 20 off" applies when store-brand item (e) is true in the first condition check
- **OD-od11-h09**: "Free shipping" requires c (app) AND d (subtotal ≥200), which is false here (d=86)
- **OD-od11-h18**: "Double points" might apply for weekend app orders with store-brand items, but membership status (b) must be "Member" (not "Regular customer" here)

## Execution Checklist
1. **Check Condition 1**: Is e (store-brand item) true?
   - Yes → Apply "CNY 20 off" (from OD-od11-h05)
2. **If Condition 1 fails**, check Condition 2: c (app) AND d (subtotal ≥200)
   - d is false (86 < 200) → Skip
3. **If Condition 2 fails**, check Condition 3: a (first order) AND b (member) AND f (weekend)
   - b is false (membership is "Regular customer") → Skip
4. **If all conditions fail**, apply default "No promotion"

## Cautions
- Membership status "Regular customer" invalidates member-specific promotions
- Subtotal <200 CNY disqualifies promotions requiring d
- Default promotion should only be applied after all conditions are explicitly false

Current observations and environment feedback always override this skill.