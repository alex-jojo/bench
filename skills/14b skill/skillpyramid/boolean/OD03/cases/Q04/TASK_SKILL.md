# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate ordered conditions using order facts (a-f) to select the correct promotion label (Double points, CNY 20 off, Free shipping, or No promotion).

## Possible Strategies
1. Check conditions in priority order using the six order facts
2. Apply the first true condition's corresponding promotion
3. Use default "No promotion" if all conditions fail

## Retrieved Lessons
- From **promotion-application-logic**: Conditions must be evaluated in strict priority order, with mutually exclusive fact combinations across conditions
- From **OD-od03-h20**: When d (subtotal ≥ CNY 200) and e (store-brand item) are both true, "CNY 20 off" is applied before weekend-based promotions
- From **OD-od03-h13**: The combination of c (app) and d (subtotal ≥ 200) may trigger "Free shipping" if evaluated earlier

## Execution Checklist
1. Verify the six order facts:
   - a: First order (true)
   - b: Membership is "Member" (true)
   - c: Order placed via app (true)
   - d: Subtotal ≥ CNY 200 (true)
   - e: Includes store-brand item (true)
   - f: Order placed on Saturday (true)

2. Evaluate conditions in priority order:
   - First condition: Check if d (subtotal ≥ 200) AND e (store-brand item) are true → applies "CNY 20 off" (per OD-od03-h20)
   - Second condition: If first is false, check c (app) AND d (subtotal) → would apply "Free shipping"
   - Third condition: If first two are false, check a (first order) AND b (member) → would apply "Double points"

3. Apply the first true condition's promotion label

## Cautions
- Conditions must be evaluated in strict priority order; do not skip or reorder
- Default "No promotion" is only used when all three conditions are false
- Fact combinations across conditions must be mutually exclusive
- OD-od03-h20 shows d+e combination takes precedence over weekend-based promotions

Current observations and environment feedback always override this skill.