# Determine Email Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns an email priority (P0-P3) using the standardized logic from the determine-email-priority skill.

## Possible Strategies
1. Check if service failure (a = true) → P0
2. Check if customer affected (b = true) and no workaround (c = true) → P0
3. Check if deadline (d = true), executive (e = true), and urgent (f = true) → P0
4. If none of the above, default to P3

## Retrieved Lessons
- **MX-mx12-h04**: No workaround (c = true) → P2
- **MX-mx12-h11**: Condition-based evaluation (a, b, c, d, e, f)
- **MX-mx12-h13**: Urgent request (f = true) with service failure (a = true) and customer unaffected (b = false) → P2

## Execution Checklist
- **a**: Service failure? (false)
- **b**: Customer affected? (false)
- **c**: No workaround available? (false)
- **d**: Deadline specified? (false)
- **e**: Sender is executive? (false)
- **f**: Urgent action requested? (true)

**Decision**: None of the three conditions (a, b+c, d+e+f) are met. Default to **P3**.

## Cautions
- Ensure conditions are evaluated in strict order.
- Urgent request (f) alone does not override other conditions.
- Default applies only when all conditions are false.
- If the email explicitly states a deadline (d = true) and the sender is an executive (e = true), and requests urgent action (f = true), then condition 3 applies (P0).