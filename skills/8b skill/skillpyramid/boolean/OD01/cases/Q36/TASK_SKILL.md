# Promotion Selection Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the correct promotion based on order conditions using a structured evaluation of subtotal (d), store-brand (e), and weekend (f) facts in sequence.

## Possible Strategies
1. Check if the merchandise subtotal meets the threshold (d)
2. If not, check for store-brand items (e)
3. If neither, check if the order was placed on a weekend (f)
4. If all conditions fail, apply the default "No promotion"

## Retrieved Lessons
- Use the shared condition evaluation logic for d, e, and f in that order
- "CNY 20 off" applies to d (subtotal ≥200)
- "Double points" applies to e (store-brand) if d is false
- "Free shipping" applies to f (weekend) if d and e are false
- Default to "No promotion" if all conditions are false

## Execution Checklist
- Check if merchandise subtotal ≥ CNY 200 (d) → if true, apply "CNY 20 off"
- If d is false, check if order includes store-brand item (e) → if true, apply "Double points"
- If e is false, check if order was placed on Saturday/Sunday (f) → if true, apply "Free shipping"
- If all conditions are false, apply "No promotion"

## Cautions
- Conditions must be evaluated in the exact order: d → e → f
- The default "No promotion" only applies if all conditions are false
- Membership status and app placement are context factors but not part of the condition evaluation sequence
- Store-brand items (e) only trigger "Double points" if subtotal condition (d) is false

Current observations and environment feedback always override this skill.