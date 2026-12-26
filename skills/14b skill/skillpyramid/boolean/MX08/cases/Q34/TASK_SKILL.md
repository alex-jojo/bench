# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) using a structured hierarchy of conditions: service failure, business impact, workaround availability, deadlines, executive senders, and explicit urgency requests.

## Possible Strategies
Evaluate conditions in strict sequence:
1. **P0**: Service failure (a) + business impact (b) + no workaround (c)
2. **P1**: (Urgent request (f) + deadline (d)) OR (business impact (b) + deadline (d))
3. **P2**: Executive sender (e) OR deadline (d) (only if P0/P1 not met)
4. **P3**: Default if none apply

## Retrieved Lessons
- **hierarchical-email-priority-evaluation-pattern**: Conditions must be evaluated in strict order (P0 > P1 > P2 > P3), with higher priorities overriding lower ones.
- **MX-mx08-h06**: Urgent requests (f) + deadlines (d) override workaround availability (c) for higher priority.
- **MX-mx08-h18**: Blocked customer work (b) + no workaround (c) justifies P0 even without deadlines.

## Execution Checklist
1. **Identify service failure (a)**: "internal processing service has failed"
2. **Check business impact (b)**: "customer's work is blocked"
3. **Confirm no workaround (c)**: "no workaround available"
4. **Verify P0 condition**: If a, b, and c are all true → assign **P0**
5. **Check for deadlines (d)**: "no delivery date or completion deadline" → d = false
6. **Check for urgent request (f)**: "follow up on the usual schedule" → f = false
7. **If P0 not met, check P1**: (f + d) or (b + d) → not applicable (d = false)
8. **If P1 not met, check P2**: Executive sender (e = true) → would assign P2 if no higher conditions apply
9. **Default to P3** if none apply

## Cautions
- **Evaluation Order**: Always check P0 first (a + b + c) before lower priorities.
- **Non-Overriding Factors**: Executive status (e) or deadlines (d) alone do not trigger higher priorities unless paired with other conditions (e.g., b + d for P1).
- **Urgency Requires Explicit Request**: f must be explicitly stated to trigger P1 or P2.

Current observations and environment feedback always override this skill.