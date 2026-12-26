# Promotion Eligibility Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate the order's attributes to determine the applicable promotion from the four options: "Double points", "CNY 20 off", "Free shipping", or "No promotion".

## Possible Strategies
1. Check if the customer is a member (b) or the subtotal meets the CNY 200 threshold (d) first, as these conditions are prioritized in the evaluation sequence.
2. If those conditions are not met, evaluate store-brand item (e), subtotal ≥ CNY 200 (d), or weekend order (f) in sequence.
3. If all conditions are false, default to "No promotion".

## Retrieved Lessons
- **od-od01-h20**: Prioritize checking membership (b) or subtotal (d) first, then evaluate store-brand (e), subtotal (d), or weekend (f) conditions.
- **cny-20-off-condition-check**: Sequentially verify store-brand (e) → subtotal (d) → weekend (f) for promotion eligibility.
- **od-od01-h09**: Double points apply when the customer is a first-time member (a) and a member (b), but this is secondary to CNY 20 off conditions.

## Execution Checklist
1. **Check membership (b)**: If true, apply "CNY 20 off".
2. **If membership is false, check subtotal (d)**: If true, apply "CNY 20 off".
3. **If both b and d are false, check store-brand (e)**: If true, apply "CNY 20 off".
4. **If e is false, check subtotal (d)**: If true, apply "CNY 20 off".
5. **If d is false, check weekend (f)**: If true, apply "CNY 20 off".
6. **If all conditions are false, default to "No promotion"**.

## Cautions
- Ensure conditions are evaluated in the correct order (b → d → e → d → f).
- Avoid overlapping conditions (e.g., membership and app usage) unless explicitly allowed.
- If the customer is a first-time member (a) and a member (b), "Double points" may apply, but this is secondary to CNY 20 off conditions.

Current observations and environment feedback always override this skill.