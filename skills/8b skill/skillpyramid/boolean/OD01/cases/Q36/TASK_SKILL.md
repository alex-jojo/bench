# Promotion Eligibility Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion based on the evaluation of ordered conditions derived from the order details.

## Possible Strategies
1. Check if the order includes a store-brand item (e), subtotal meets threshold (d), or placed on weekend (f) in sequence.
2. If none of these conditions are met, default to "No promotion".

## Retrieved Lessons
- Use sequential evaluation of store-brand item (e), subtotal threshold (d), and weekend order (f) as per the cny-20-off-condition-check skill.
- Prioritize membership status (b) and subtotal (d) over other conditions when applicable.

## Execution Checklist
- Check if `e` (store-brand item) is true. If yes, apply "CNY 20 off".
- If `e` is false, check if `d` (subtotal ≥ CNY 200) is true. If yes, apply "CNY 20 off".
- If both `e` and `d` are false, check if `f` (weekend order) is true. If yes, apply "CNY 20 off".
- If all conditions (e, d, f) are false, default to "No promotion".

## Cautions
- Assumes condition order from retrieved skills; requires exact fact matching.
- Does not handle combinations involving other promotions or overrides.
Current observations and environment feedback always override this skill.