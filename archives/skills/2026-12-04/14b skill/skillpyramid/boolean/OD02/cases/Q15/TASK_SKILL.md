# Promotion Evaluation Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate promotion eligibility based on order facts, applying the first matching condition from three ordered checks

## Possible Strategies
1. Check if store-brand item (e) and subtotal ≥ CNY 200 (d) for "Free shipping"
2. Check if Member (b) and weekend order (f) for alternate promotion
3. Check if first order (a) and subtotal ≥ CNY 200 (d) for "CNY 20 off"
4. Default to "No promotion" if all conditions fail

## Retrieved Lessons
- od-od02-h17: Store-brand item (e) and subtotal (d) trigger "Free shipping" when both are true
- od-od02-h02: Member status (b) and app channel (c) qualify for "Free shipping" (not applicable here)
- od-od02-h10: First order (a) + subtotal (d) = "CNY 20 off" (a is false in this case)

## Execution Checklist
1. Verify store-brand item presence (e) and subtotal ≥ CNY 200 (d)
   - Both are true in this case (e: "Includes a store-brand item", d: 218 CNY)
   - Apply "Free shipping" promotion immediately if both conditions are met
2. If first condition fails, check Member status (b) and weekend order (f)
   - b is true (Member), f is true (Saturday)
   - However, this condition would only be evaluated if the first condition failed
3. If all conditions fail, apply default "No promotion"

## Cautions
- Ensure each fact is used exactly once across all conditions
- Verify order channel (Website vs App) for membership-based promotions
- Confirm weekend (Saturday/Sunday) status for day-based conditions
- The order was placed via Website (c is false), so app-specific promotions do not apply

Current observations and environment feedback always override this skill.