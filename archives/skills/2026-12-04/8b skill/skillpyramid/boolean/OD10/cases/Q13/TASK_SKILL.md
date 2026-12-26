# Promotion Selection Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion by evaluating three ordered conditions and a default fallback when all conditions are false.

## Possible Strategies
Evaluate conditions in sequence: 
1. Check if customer has no prior orders (a) and is a member (b)
2. Check if order includes store-brand item (e) and subtotal ≥ CNY 200 (d)
3. Check if order was placed on weekend (f)

If all conditions fail, apply default "No promotion".

## Retrieved Lessons
- When a, b, and c are all false, apply "No promotion" (od-od10-h08)
- Use sequential condition evaluation with default fallback (od-od10-h17)
- Conditions must be explicitly ordered for promotion selection (od10-h05)

## Execution Checklist
1. Check if customer has no prior orders (a) - false (prior orders = 2)
2. Check if membership status is "Member" (b) - false (Regular customer)
3. Check if order placed through app (c) - false (Website)
4. Check if subtotal ≥ CNY 200 (d) - false (86 CNY)
5. Check if store-brand item (e) - false (Third-party brands only)
6. Check if order on weekend (f) - false (Wednesday)
7. All conditions failed - apply default "No promotion"

## Cautions
- Conditions must be evaluated in the specified order
- Default is only used when all conditions are false
- Ensure exact fact matching for condition evaluation

Current observations and environment feedback always override this skill.