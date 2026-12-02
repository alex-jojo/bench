# Priority Determination Based on Email Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) based on service failure, customer impact, no workaround, deadline, executive sender, and urgent request in strict order of precedence.

## Possible Strategies
1. Check for service failure (a): If true, assign P0.
2. Check if customer's business is affected (b): If true, assign P1.
3. Check for no workaround (c): If true, assign P2.
4. Check for deadline (d): If true, assign P0.
5. Check if sender is executive (e): If true, assign P0.
6. Check for urgent request (f): If true, assign P0.
7. Default: Assign P3 if none of the above conditions are true.

## Retrieved Lessons
- **MX-mx01-priority-determination**: Evaluates service failure (a), customer impact (b), no workaround (c), deadline (d), executive sender (e), and urgent request (f) in strict order of precedence. Deadlines and executive sender status override lower-priority conditions if true.

## Execution Checklist
- **Check condition a (service failure)**: The email reports a service failure (confirmed by technical team). → **True** → Assign P0.
- **Check condition b (customer impact)**: Customer confirms work is unaffected. → **False**.
- **Check condition c (no workaround)**: No workaround available. → **True** (but overridden by a).
- **Check condition d (deadline)**: Delivery must be completed by 09:00 on November 10. → **True** (overrides c).
- **Check condition e (executive sender)**: Sender is COO. → **True** (overrides d).
- **Check condition f (urgent request)**: "This is urgent. Please act immediately." → **True** (overrides e).

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f).
- Deadlines (d) and urgent requests (f) override lower-priority conditions if true.
- Default (P3) applies only when none of the conditions are true.
- Current observations and environment feedback always override this skill.