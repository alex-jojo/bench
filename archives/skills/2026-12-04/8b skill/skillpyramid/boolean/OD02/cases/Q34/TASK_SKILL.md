# Promotion Eligibility Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion based on customer order characteristics and system rules.

## Possible Strategies
Evaluate conditions in the priority sequence d > e > f > a > b > c using the shared condition-evaluation-order logic. Apply the first true condition's promotion or default to "No promotion" if all conditions fail.

## Retrieved Lessons
- **condition-evaluation-order**: Conditions must be checked in the fixed priority sequence d > e > f > a > b > c.
- **od-od02-h09**: "Double points" applies when app channel (c) and subtotal (d) are both true.
- **od-od02-h12**: "Free shipping" applies when weekend (f) is the first true condition and higher-priority conditions (d/e) are false.
- **od-od02-h08**: "CNY 20 off" applies when subtotal (d) is the first true condition.

## Execution Checklist
1. **Check d (subtotal ≥ CNY 200)**: The subtotal is 218, so d is true.
2. **Verify higher-priority conditions**: Since d is the first true condition, no higher-priority conditions (e/f) are checked.
3. **Apply promotion**: Based on d being true, apply "CNY 20 off".
4. **Confirm no overrides**: Ensure no other conditions (a/b/c) override d's result.

## Cautions
- Strictly follow the priority sequence d > e > f > a > b > c.
- "CNY 20 off" is applied only when d is the first true condition.
- Ensure all six facts are available for complete evaluation.
- Default to "No promotion" only when all conditions fail.

Current observations and environment feedback always override this skill.