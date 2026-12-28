# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the urgency of an email based on service failure, customer impact, workaround availability, deadlines, sender role, and explicit urgency requests.

## Possible Strategies
Evaluate the email against the three primary conditions in order: service failure (a), customer impact (b), and no workaround (c). If none apply, default to P3. Check for executive sender (e) and explicit urgency (f) as secondary factors if the primary conditions are false.

## Retrieved Lessons
- **MX-mx04-h17**: Service failure (a) is true, but customer is unaffected (b false), no workaround (c true), and sender asks for usual schedule (f false). Despite a being true, the priority is P3 due to the interplay of factors like customer impact and deadlines.
- **MX-mx04-h12**: Executive sender (e) and no workaround (c) lead to P2, overriding urgency (f) and deadline (d) if applicable.
- **MX-mx04-h10**: Service failure (a) and customer impact (b) typically map to P0, but feedback indicates P1 or P2 if other conditions negate urgency.
- **MX-mx04-h19**: Executive (e) and urgency (f) alone do not override the default (P1) if service failure (a), customer impact (b), or no workaround (c) are false.
- **MX-mx04-h08**: No workaround (c) directly triggers P0.
- **MX-mx04-h02**: Service failure (a) overrides other conditions, leading to P0.

## Execution Checklist
1. **Check for service failure (a)**: If true, assign P0.
2. **If a is false, check customer impact (b)**: If true, assign P1.
3. **If b is false, check no workaround (c)**: If true, assign P2.
4. **If all three are false, default to P3**.
5. **Check for executive sender (e)**: Only applies if a, b, c are false.
6. **Check for explicit urgency (f)**: Only applies if a, b, c are false.

## Cautions
- Conditions are evaluated in strict order (a → b → c).
- Executive role (e) and explicit urgency (f) only override the default (P3) if a, b, c are false.
- Deadlines (d) and other factors are secondary to the three primary conditions.
- Always prioritize the first true condition (a, b, or c) over secondary factors.
Current observations and environment feedback always override this skill.