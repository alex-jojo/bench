# Determine Email Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns an email priority (P0-P3) using the standardized logic from the determine-email-priority skill.

## Possible Strategies
1. Check if the email reports a service failure (a = true) → P0
2. Check if the customer's business is affected (b = true) and no workaround is available (c = true) → P0
3. Check if a deadline is stated (d = true), sender is executive (e = true), and urgent action is requested (f = true) → P0
4. If none of the above, default to P3

## Retrieved Lessons
- **MX-mx12-h11**: Prioritize based on service failure, customer impact, or urgent requests.
- **MX-mx12-h13**: Assign P2 if service failure is reported and sender is executive.
- **MX-mx12-h04**: Correctly identify P2 when no workaround is available (even if other conditions apply).

## Execution Checklist
- **Check a (service failure)**: The email reports a service failure? False (service is running normally).
- **Check b (customer affected)**: Customer's business is affected? True (work is blocked).
- **Check c (no workaround)**: No workaround available? False (workaround is available).
- **Check d (deadline)**: Deadline stated? False (no agreed date).
- **Check e (executive)**: Sender is executive? False (Project Specialist).
- **Check f (urgent action)**: Urgent action requested? False (follow usual schedule).

## Cautions
- Ensure conditions are evaluated in strict order.
- Avoid over-reliance on single facts; consider context and interdependencies between conditions.
- The default (P3) applies only when all conditions are false.
- If multiple conditions are true, the first true condition determines the priority.