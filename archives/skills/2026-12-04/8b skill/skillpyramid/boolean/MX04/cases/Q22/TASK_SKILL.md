# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, deadlines, sender role, and urgency.

## Possible Strategies
1. Check for service failure (a) first. If true, assign P0.
2. If no service failure, check for customer impact (b). If true, assign P1.
3. If no customer impact, check for no workaround (c). If true, assign P2.
4. If all three conditions are false, evaluate the default (d, e, f):
   - Deadline (d) → P2
   - Executive sender (e) → P3
   - Urgent request (f) → P0

## Retrieved Lessons
- **MX-mx04-h02**: Service failure (a), customer impact (b), and no workaround (c) together trigger P0.
- **MX-mx04-h06**: Urgent request (f) overrides other conditions and triggers P0.
- **MX-mx04-h11**: Deadline (d) maps to P2, even if other conditions are true.
- **MX-mx04-h07**: Urgent request (f) takes precedence over deadlines (d) and triggers P0.
- **MX-mx04-h04**: Executive sender (e) and deadline (d) trigger P3, but deadline (d) alone maps to P2.

## Execution Checklist
1. **Check service failure (a)**: Is the email reporting a service failure?  
   - If **true**, assign **P0**.
2. **Check customer impact (b)**: Is the customer's business affected?  
   - If **true**, assign **P1**.
3. **Check no workaround (c)**: Is there no workaround available?  
   - If **true**, assign **P2**.
4. **Evaluate default (d, e, f)** if all three conditions are false:
   - **Deadline (d)**: If a deadline is stated, assign **P2**.
   - **Executive sender (e)**: If sender is an executive, assign **P3**.
   - **Urgent request (f)**: If urgent action is requested, assign **P0**.

## Cautions
- **Condition ordering**: Service failure (a) takes precedence over customer impact (b) and no workaround (c). Always evaluate a first.
- **Deadline ambiguity**: Deadline (d) maps to P2, but urgent request (f) overrides it.
- **Executive sender**: Executive (e) triggers P3, but this is only evaluated if all three conditions (a, b, c) are false.
- **Urgent request**: Explicit urgent requests (f) directly trigger P0, even if other conditions are true.

Current observations and environment feedback always override this skill.