# Promotion Selection Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion based on ordered conditions using shared condition evaluation logic. The promotion is determined by the first true condition in sequence, with "No promotion" as the default if all conditions are false.

## Possible Strategies
1. Evaluate conditions in sequence using shared logic
2. Check for store-brand item (e) first as it has priority
3. If e is true, apply "Free shipping"
4. If e is false, check Saturday (f) condition
5. If f is true, apply "Double points"
6. If all conditions false, use default "No promotion"

## Retrieved Lessons
- When both app (c) and store-brand (e) are true, "Free shipping" applies (od-od06-h20)
- Store-brand item (e) has priority over Saturday (f) and subtotal (d) conditions (od-od06-h15)
- Conditions must be evaluated in sequence with e > f > d priority (od-od06-h14)
- Default promotion is "No promotion" when all conditions fail (od-od06-h09)

## Execution Checklist
- Check if store-brand item (e) is true: Yes
- Since e is true and has priority, apply "Free shipping"
- No need to evaluate remaining conditions

## Cautions
- Conditions must follow e > f > d priority order
- "CNY 20 off" is explicitly excluded per feedback
- Default promotion only applies if all conditions are false
- Ensure conditions use facts a, b, c, d, e, f exactly once

Current observations and environment feedback always override this skill.