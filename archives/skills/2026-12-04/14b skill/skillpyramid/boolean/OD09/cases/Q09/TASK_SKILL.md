# Promotion Evaluation for Checkout

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion label based on the order's factual conditions using a standardized evaluation sequence.

## Possible Strategies
Evaluate conditions in priority order: a AND b → d AND e → f AND c → default. Use shared promotion evaluation logic to map condition matches to promotion labels.

## Retrieved Lessons
- **od-od09-h02**: First-order/app/subtotal conditions require delegation to shared evaluation logic.
- **od-od09-h12**: Membership status (b) and subtotal (d) being false may lead to "No promotion" if other conditions fail.
- **OD-od09-h01**: Store-brand items (e) and weekend placements (f) can trigger "Free shipping" if subtotal (d) is met, but this case has d=false.

## Execution Checklist
1. Check if a (first order) AND b (member) is true → "Double points"
   - a=true, b=false → Skip
2. Check if d (subtotal ≥ 200) AND e (store-brand) is true → "Free shipping"
   - d=false, e=true → Skip
3. Check if f (weekend) AND c (app) is true → "CNY 20 off"
   - f=true, c=true → Apply "CNY 20 off"
4. If all conditions false → "No promotion"

## Cautions
- Membership status (b) is false here ("Regular customer"), which affects condition 1.
- Subtotal (d) is false (86 < 200), which affects condition 2.
- Ensure the third condition (f AND c) is evaluated correctly for "CNY 20 off".

Current observations and environment feedback always override this skill.