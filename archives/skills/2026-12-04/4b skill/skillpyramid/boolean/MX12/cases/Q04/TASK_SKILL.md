# Determine Email Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, workaround availability, deadlines, sender role, and urgency.

## Possible Strategies
1. Check if the email reports a service failure (a = true) → P0.
2. Check if the customer's business is affected (b = true) and no workaround is available (c = true) → P0.
3. Check if the email states a deadline (d = true), sender is executive (e = true), and urgent action is requested (f = true) → P0.
4. Default to P3 if none of the above conditions apply.

## Retrieved Lessons
- **MX-mx12-h11**: Prioritize based on service failure, customer impact with no workaround, or deadline with executive urgency.
- **MX-mx12-h13**: Assign P2 if service failure is reported, customer is unaffected, and sender is executive or requests urgent action.
- **MX-mx12-h04**: Correctly identifies P2 when no workaround is available (c = true).

## Execution Checklist
- **Check service failure (a)**: The email reports a service failure (true).
- **Check customer impact (b) and no workaround (c)**: Customer's work is blocked (b = true), but a workaround is available (c = false).
- **Check deadline (d), executive (e), and urgent action (f)**: No deadline agreed (d = false), sender is executive (e = true), and urgent action is requested (f = true).
- **Apply first true condition**: Service failure (a = true) → P0.

## Cautions
- Conditions must be evaluated in strict order. 
- Deadline (d) and executive (e) must both be true for condition 3.
- Urgent request (f) alone does not override other conditions.
- Default applies only when all conditions are false.
- Current observations and environment feedback always override this skill.