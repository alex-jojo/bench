# Determine Email Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify an email's priority (P0-P3) using the standardized logic from the determine-email-priority skill.

## Possible Strategies
1. Check if service failure (a = true) → P0
2. Check if customer affected (b = true) and no workaround (c = true) → P0
3. Check if deadline (d = true), executive (e = true), and urgent (f = true) → P0
4. Default to P3 if none of the above apply

## Retrieved Lessons
- **MX-mx12-h04**: No workaround (c = true) → P2, but in this case c = false.
- **MX-mx12-h11**: Condition-based evaluation with strict order.
- **MX-mx12-h18**: Delegation to shared logic for condition checks.
- **MX-mx12-h19**: Standardized evaluation of service failure, customer impact, and urgent requests.

## Execution Checklist
- **Check a (service failure)**: The email reports a service failure → **true** → P0
- **Check b (customer affected) and c (no workaround)**: Customer is affected (b = true), but workaround is available (c = false) → **false**
- **Check d (deadline), e (executive), and f (urgent)**: Deadline (d = true), executive (e = true), urgent (f = true) → **true** (but a is already true, so this step is redundant)
- **Default to P3**: Not applicable since a is true

## Cautions
- Conditions must be evaluated in strict order. The first true condition determines the priority.
- Ensure all six facts (a, b, c, d, e, f) are accounted for across conditions.
- If a is true, priority is P0 regardless of other conditions.
- The email explicitly asks for urgent action (f = true), but this does not override the first true condition (a).
- The workaround availability (c = false) does not affect the priority in this case since a is true.

Current observations and environment feedback always override this skill.