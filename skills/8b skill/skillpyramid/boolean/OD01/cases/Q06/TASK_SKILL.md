# Evaluate Promotion Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Applies promotion rules based on order facts d (subtotal ≥200), e (store-brand), and f (weekend) in a specific evaluation sequence.

## Possible Strategies
1. Check if the merchandise subtotal before discounts and shipping is ≥ CNY 200 (fact d). If true, apply "CNY 20 off".
2. If fact d is false, check if the order includes a store-brand item (fact e). If true, apply "Double points".
3. If fact e is false, check if the order was placed on Saturday or Sunday (fact f). If true, apply "Free shipping".
4. If all facts are false, apply default "No promotion".

## Retrieved Lessons
- Prioritize condition evaluation order: d → e → f as defined in shared logic.
- "CNY 20 off" applies to fact d (subtotal ≥200).
- "Double points" applies to fact e (store-brand) if d is false.
- "Free shipping" applies to fact f (weekend) if both d and e are false.
- Default "No promotion" if all conditions are false.

## Execution Checklist
- Check if merchandise subtotal before discounts and shipping is ≥ CNY 200:
  - If true, select "CNY 20 off".
- If subtotal condition is false, check if order includes store-brand item:
  - If true, select "Double points".
- If store-brand condition is false, check if order was placed on Saturday or Sunday:
  - If true, select "Free shipping".
- If all conditions are false, select "No promotion".

## Cautions
- Ensure conditions are evaluated in the exact order: d → e → f.
- Do not override the evaluation sequence defined in shared logic.
- Verify the subtotal is calculated before discounts and shipping.
- Confirm the order day is correctly identified as weekend (Saturday/Sunday).
Current observations and environment feedback always override this skill.