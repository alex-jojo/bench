# Email PriorityEvaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, workaround availability, deadlines, sender role, and urgency cues in sequence.

## Possible Strategies
1. Check for service failure (a) first. If true, assign P0.
2. If a is false, check for no workaround (c). If true, assign P2.
3. If c is false, check if customer's business is affected (b). If true, assign P1.
4. If b is false, check for deadline (d). If true, assign P0.
5. If d is false, check if sender is executive (e). If true, assign P2.
6. If e is false, check for urgent request (f). If true, assign P0.
7. Default to P3 if none of the above conditions are met.

## Retrieved Lessons
- **EmailPriorityEvaluator**: Sequential condition checking with strict order (a → c → b → d → e → f).
- **MX-mx10-h19**: Service failure (a) always triggers P0, overriding other conditions.
- **MX-mx10-h18**: Service failure (a) and customer impact (b) together trigger P0.

## Execution Checklist
- **Check a (service failure)**: "Internal processing service is running normally" → false.
- **Check c (no workaround)**: "Workaround is available" → false.
- **Check b (customer affected)**: "Customer's work is blocked" → true → assign **P1**.
- **Check d (deadline)**: No deadline mentioned → false.
- **Check e (executive)**: Sender is CFO (executive) → true, but b is already true → P1 remains.
- **Check f (urgent request)**: "Follow usual schedule" → false.

## Cautions
- Conditions must be evaluated strictly in order (a → c → b → d → e → f).
- Default (P3) applies only when all conditions are false.
- Executive role (e) and urgent request (f) override lower-priority conditions only if higher-priority conditions (a, c, b, d) are false.
- Always verify that "service failure" (a) is explicitly stated in the email body.

Current observations and environment feedback always override this skill.