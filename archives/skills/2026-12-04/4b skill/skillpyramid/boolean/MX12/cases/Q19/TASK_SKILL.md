# Determine Email Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns an email priority (P0-P3) using the standardized logic from the determine-email-priority skill.

## Possible Strategies
Evaluate the email against conditions a (service failure), b (customer impact), c (workaround), d (deadline), e (executive sender), and f (urgent request) in order. The first true condition determines the priority. If none apply, default to P3.

## Retrieved Lessons
- **MX-mx12-h04**: No workaround available → P2 (not applicable here as workaround is available).
- **MX-mx12-h11**: Service failure/customer impact/urgent request → P0 (not applicable here as service is normal and customer is unaffected).
- **MX-mx12-h13**: Executive sender/urgent request → P2 (not applicable here as deadline is not specified).

## Execution Checklist
1. **Check for service failure (a)**: The email states the service is running normally → **false**.
2. **Check if customer affected (b) and no workaround (c)**: Customer is unaffected, workaround is available → **false**.
3. **Check if deadline (d), executive (e), and urgent (f)**: Deadline not specified, but sender is executive and urgent request is made → **false** (deadline is required for condition 3).
4. **Default to P3**: None of the conditions are met → **P3**.

## Cautions
- Conditions must be evaluated in strict order.
- Urgent requests (f) alone do not override other conditions unless deadline (d) and executive (e) are also true.
- Default applies only when all conditions are false.
- Current observations and environment feedback always override this skill.