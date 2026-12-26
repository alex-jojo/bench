# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0, P1, P2, or P3) of an email based on predefined conditions related to service failure, customer impact, workaround availability, deadlines, executive sender, and urgent requests.

## Possible Strategies
1. Check for service failure (a). If true, assign P0.
2. If no service failure, check if customer business is affected (b) or no workaround is available (c). If either is true, assign P1.
3. If neither b nor c is true, check for a deadline (d), executive sender (e), or explicit urgent request (f). If any is true, assign P0.
4. If none of the above conditions are met, assign P3.

## Retrieved Lessons
- **MX-mx03-h04**: Customer impact (b) or no workaround (c) triggers P1.
- **MX-mx03-h15**: Service failure (a) triggers P0 unless overridden by other factors.
- **MX-mx03-h18**: Deadline (d) alone triggers P1 if no higher-priority conditions are met.
- **MX-mx03-h02**: Urgent request (f) is only considered if not overridden by earlier conditions.

## Execution Checklist
- **Check a (service failure)**: Is the email reporting a service failure?  
  - **False** (service is confirmed normal).
- **Check b (customer impact) or c (no workaround)**: Is the customer's business affected or is there no workaround?  
  - **True** (customer's work is blocked, but a workaround is available).
- **Check d (deadline), e (executive), or f (urgent request)**: Is there a deadline, executive sender, or explicit urgent request?  
  - **True** (deadline is mentioned), but **f (urgent request)** is negated by "follow the usual schedule".
- **Default (P3)**: If none of the above conditions are true, assign P3.

## Cautions
- Conditions must be evaluated in strict order: a → b/c → d/e/f.
- A deadline (d) alone does not override customer impact (b) or no workaround (c) if those conditions are true.
- An explicit urgent request (f) is only considered if no higher-priority conditions (a, b, c) are met.
- The sender's role (e) is only relevant if a, b, c are all false.