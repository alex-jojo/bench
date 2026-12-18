# Evaluate Promotion Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Applies promotion rules based on order facts d (subtotal ≥200), e (store-brand), and f (weekend) in a specific evaluation sequence.

## Possible Strategies
1. Check if merchandise subtotal meets threshold (d)
2. Verify presence of store-brand item (e)
3. Confirm order placement on weekend (f)
4. Apply first true condition's promotion; default to "No promotion" if all false

## Retrieved Lessons
- Use shared condition evaluation logic from evaluate-promotion-conditions for d/e/f facts
- Prioritize conditions in order: d → e → f
- Apply "CNY 20 off" for d, "Double points" for e, "Free shipping" for f
- Default to "No promotion" if all conditions are false

## Execution Checklist
- Check if fact d (subtotal ≥200) is true. If yes, apply "CNY 20 off"
- If d is false, check if fact e (store-brand) is true. If yes, apply "Double points"
- If e is false, check if fact f (weekend) is true. If yes, apply "Free shipping"
- If all facts are false, apply default "No promotion"

## Cautions
- Conditions must be evaluated in the specified order (d → e → f)
- Each condition uses exactly one of the facts d, e, or f
- Default is only used when all three conditions are false
- Cannot be used independently of promotion mapping rules

Current observations and environment feedback always override this skill.