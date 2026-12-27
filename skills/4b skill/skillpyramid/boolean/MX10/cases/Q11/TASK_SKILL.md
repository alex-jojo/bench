# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority of an email based on service failure, customer impact, workaround availability, deadlines, sender role, and explicit urgency.

## Possible Strategies
1. Check for service failure (a) first. If true, assign P0.
2. If no service failure, check for customer impact (b). If true, assign P1.
3. If no customer impact, check for no workaround (c). If true, assign P2.
4. If no workaround, check for deadline (d). If true, assign P0.
5. If no deadline, check if sender is executive (e). If true, assign P2.
6. If no executive, check for explicit urgent request (f). If true, assign P0.
7. Default to P3 if none of the conditions are met.

## Retrieved Lessons
- **MX-mx10-h19**: If service failure (a) is true, priority is always P0 regardless of other factors.
- **EmailPriorityEvaluator**: Conditions are evaluated in strict order (a → c → b → d → e → f).
- **MX-mx10-h04**: Service failure triggers immediate P0 priority.

## Execution Checklist
- **Check condition a (service failure)**: "internal processing service has failed" → **True** → Assign **P0**.
- **Verify no subsequent conditions override a**: The email explicitly states "This is urgent. Please act immediately..." (f is true), but a is checked first and takes precedence.
- **Confirm no workaround (c)**: "We have verified that a workaround is available" → **False**.
- **Check customer impact (b)**: "customer has confirmed that their work is proceeding normally" → **False**.
- **Deadline (d)**: "We have not agreed on a delivery date" → **False**.
- **Sender role (e)**: "Project Specialist" → **False**.

## Cautions
- Always prioritize **P0** if service failure (a) is explicitly stated.
- The first true condition in the sequence (a → c → b → d → e → f) determines the priority.
- Explicit urgent requests (f) do not override service failure (a) as per organizational policy.
- Current observations and environment feedback always override this skill.