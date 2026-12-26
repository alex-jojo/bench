# Email Priority Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on predefined conditions in a specific evaluation order.

## Possible Strategies
Evaluate conditions in strict sequence: 
1. Check if (a AND b AND c) → P0
2. Check if (d AND (e OR f)) → P1
3. Check if (f) → P2
4. Default to P3 if none apply

## Retrieved Lessons
- **email-priority-evaluation-logic**: Conditions must be evaluated in strict sequence with no overrides. Executive sender (e) and deadline (d) together trigger P1.
- **MX-mx11-h11**: Executive involvement (e) is critical but requires combination with deadline (d) for higher priority. "Follow usual schedule" explicitly negates urgent request (f).
- **MX-mx11-h07**: Executive sender (e) alone does not automatically trigger P0 without additional conditions like service failure (a) or business impact (b).

## Execution Checklist
1. **Verify service failure (a)**: Check if email explicitly reports a service failure.
2. **Check business impact (b)**: Confirm if customer's work is affected.
3. **Confirm no workaround (c)**: Verify if workaround availability is explicitly stated as false.
4. **If a, b, c all true → Assign P0**
5. **Else, check deadline (d)**: Look for explicit deadline statement.
6. **Check executive sender (e)**: Confirm sender role is executive.
7. **Check urgent request (f)**: Look for explicit "urgent" or "immediate" language.
8. **If (d AND (e OR f)) → Assign P1**
9. **Else if (f) → Assign P2**
10. **Else → Default to P3**

## Cautions
- Conditions must be evaluated in strict sequence; earlier conditions override later ones.
- "Follow usual schedule" explicitly negates urgent request (f) even if deadline is near.
- Deadline (d) alone does not justify higher priority without additional factors (e or f).
- Executive sender (e) requires combination with deadline (d) or urgent request (f) to trigger P1.

Current observations and environment feedback always override this skill.