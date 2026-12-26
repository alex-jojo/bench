# Promotion Eligibility Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate promotion based on sequential evaluation of order conditions. Applies "CNY 20 off" for the first true condition among store-brand item (e), subtotal ≥ CNY 200 (d), or weekend order (f). Defaults to "No promotion" if all conditions are false.

## Possible Strategies
1. Check if the order includes a store-brand item (e)
2. Verify if the subtotal meets the CNY 200 threshold (d)
3. Confirm if the order was placed on a weekend (f)
4. If all conditions are false, default to "No promotion"

## Retrieved Lessons
- Prioritize evaluating store-brand item (e) first, then subtotal (d), then weekend (f) as per condition order
- Use "CNY 20 off" for the first true condition
- Default to "No promotion" only when all conditions fail

## Execution Checklist
- Check if `e` (store-brand item) is true: 
  - If true, apply "CNY 20 off"
  - If false, check `d` (subtotal ≥ CNY 200)
    - If true, apply "CNY 20 off"
    - If false, check `f` (Saturday/Sunday)
      - If true, apply "CNY 20 off"
      - If false, default to "No promotion"

## Cautions
- Conditions must be evaluated in exact order: e → d → f
- Default only applies if all three conditions are false
- Ensure subtotal is checked before weekend order (f)
- Verify store-brand item (e) is explicitly confirmed in the order details

Current observations and environment feedback always override this skill.