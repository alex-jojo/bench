# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, and organizational policies.

## Possible Strategies
1. Check for service failure (a), customer impact (b), and no workaround (c) in order.
2. If all three are false, evaluate deadline (d), executive sender (e), and urgent request (f) as default conditions.
3. Map the first true condition to the corresponding priority (P0-P3).

## Retrieved Lessons
- **MX-mx04-h02**: Service failure (a), customer impact (b), and no workaround (c) together trigger P0.
- **MX-mx04-h04**: If all three conditions (a, b, c) are false, the default (d, e, f) applies, mapping to P3.
- **MX-mx04-h06**: Urgent request (f) overrides other conditions for P0.
- **MX-mx04-h11**: Deadline (d) alone maps to P2.
- **MX-mx04-h07**: Explicit urgent request (f) triggers P0.
- **MX-mx04-h17**: Service failure (a) and deadline (d) create priority conflicts.

## Execution Checklist
1. **Check Service Failure (a)**: Is the email reporting a service failure?  
   - If **true**, assign **P0**.
2. **Check Customer Impact (b)**: Is the customer's business affected?  
   - If **true**, assign **P1**.
3. **Check Workaround Availability (c)**: Is no workaround available?  
   - If **true**, assign **P2**.
4. **Default Conditions (d, e, f)**: If all three conditions (a, b, c) are false:  
   - **Deadline (d)**: Assign **P2**.  
   - **Executive Sender (e)**: Assign **P3**.  
   - **Urgent Request (f)**: Assign **P0**.  

## Cautions
- **Conflicting Conditions**: Service failure (a) with a deadline (d) requires explicit priority rules.
- **Executive Sender (e)** and deadline (d) have overlapping influence.
- **Urgent Request (f)** supersedes all other conditions.
- **Deadline (d)** alone maps to **P2**, but may be overridden by urgent request (f).

Current observations and environment feedback always override this skill.