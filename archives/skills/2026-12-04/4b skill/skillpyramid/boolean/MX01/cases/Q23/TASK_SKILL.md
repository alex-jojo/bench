# Priority Determination Based on Email Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns email priority (P0-P3) based on specific conditions in a fixed order, prioritizing urgency and impact.

## Possible Strategies
Evaluate the email against six facts (a, b, c, d, e, f) in order of precedence. The first true condition dictates the priority. If none apply, default to P3.

## Retrieved Lessons
- **Service failure (a)**: Immediate priority (P0) if confirmed.
- **Customer impact (b)**: P1 if business is blocked.
- **No workaround (c)**: P2 if no solution available.
- **Deadline (d)**: P0 if a specific deadline is stated.
- **Executive sender (e)**: P0 if sender is an executive.
- **Urgent request (f)**: P0 if explicit urgent/immediate action is requested.

## Execution Checklist
1. **Check for service failure (a)**: "Internal processing service has failed" → **True** → Assign **P0**.
2. **Check for customer business impact (b)**: "Customer has confirmed their work is blocked" → **True**, but **a** takes precedence → **P0** remains.
3. **Check for no workaround (c)**: "No workaround available" → **True**, but **a** takes precedence → **P0** remains.
4. **Check for deadline (d)**: "Delivery must be completed by 09:00 on November 10" → **True**, but **a** takes precedence → **P0** remains.
5. **Check for executive sender (e)**: Sender is "Project Specialist" → **False**.
6. **Check for urgent request (f)**: "This is urgent. Please act immediately" → **True**, but **a** takes precedence → **P0** remains.

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f).
- Overlooked facts may lead to incorrect priority assignments.
- Deadlines (d) and urgent requests (f) override lower-priority conditions if true, but only if earlier conditions (like a) are not met.
- Current observations and environment feedback always override this skill.