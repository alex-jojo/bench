# Promotion Selection Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on ordered conditions using the provided order facts and condition evaluation logic.

## Possible Strategies
1. Evaluate conditions in sequence using the shared condition evaluation logic
2. Check if store-brand item (e) is true first
3. If not, check if Saturday (f) is true
4. If not, check if subtotal ≥ CNY 200 (d) is true
5. Default to "No promotion" if all conditions are false

## Retrieved Lessons
- Use the condition-evaluation-logic to check conditions in sequence
- Prioritize store-brand item (e) as the first condition
- Apply "Free shipping" when e is true
- Use "Double points" when Saturday (f) is true
- Use "CNY 20 off" when subtotal ≥ CNY 200 (d) is true
- Default to "No promotion" when all conditions are false

## Execution Checklist
- Check if store-brand item (e) is true: Yes
- Check if Saturday (f) is true: Yes
- Check if subtotal ≥ CNY 200 (d) is true: No (86 < 200)
- Apply promotion for first true condition: e (store-brand item) → "Free shipping"
- Confirm "Free shipping" is one of the allowed labels: Yes

## Cautions
- Conditions must be evaluated in the exact order: e → f → d
- Ensure the subtotal is checked after Saturday (f)
- Verify the store-brand item condition takes priority
- Confirm "Free shipping" is available as an option
- Default to "No promotion" only if all conditions fail

Current observations and environment feedback always override this skill.