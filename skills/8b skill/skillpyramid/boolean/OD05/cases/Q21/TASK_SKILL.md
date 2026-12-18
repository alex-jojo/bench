# Promotion Selection Based on Condition Priority

## Purpose
Select the correct promotion by evaluating conditions in priority order (first order > subtotal threshold > weekend order) using a shared condition evaluation skill.

## Possible Strategies
1. Check if it's a first order (a) - this is false (prior orders = 2)
2. Verify merchandise subtotal meets threshold (d) - 218 CNY meets the ≥200 requirement
3. Confirm weekend placement (f) - Saturday is a valid weekend day

## Retrieved Lessons
- The condition-priority-evaluator skill enforces strict evaluation order: a → d → f
- Subtotal threshold (d) maps directly to "CNY 20 off" promotion
- Weekend orders (f) would override lower-priority conditions but are not needed here

## Execution Checklist
- Confirm first order status: false (prior orders = 2)
- Verify subtotal ≥ CNY 200: true (218 CNY)
- Check weekend placement: true (Saturday)
- Apply promotion for subtotal threshold: "CNY 20 off" (since d is first true condition)

## Cautions
- Ensure conditions are evaluated in exact order (a → d → f)
- Verify subtotal calculation excludes shipping costs
- Confirm weekend days are Saturday/Sunday
- Default to "No promotion" only if all conditions are false

Current observations and environment feedback always override this skill.