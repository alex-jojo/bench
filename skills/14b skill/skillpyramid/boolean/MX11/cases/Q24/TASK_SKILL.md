# Email Priority Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority level (P0-P3) for an email based on predefined conditions in a specific order of evaluation.

## Possible Strategies
Evaluate conditions in sequence: 
1. Check if service failure (a), business impact (b), and no workaround (c) are all true → assign P0
2. If not, check if (deadline (d) AND executive sender (e)) OR (deadline (d) AND urgent request (f)) → assign P1
3. If not, check if urgent request (f) is true → assign P2
4. If none apply, default to P3

## Retrieved Lessons
- From "email-priority-evaluation-logic": Conditions must be evaluated in strict sequence with the first true condition determining the priority.
- From "MX-mx11-h11": Executive sender (e) status only affects condition 2 and 3; deadline (d) alone does not justify higher priority without additional factors.
- From "MX-mx11-h06": The combination of a, b, and c (service failure, business impact, no workaround) overrides other conditions and triggers P0.
- From "MX-mx11-h07": Executive sender (e) may override standard conditions, but this requires further validation.

## Execution Checklist
1. **Identify service failure (a):** Check if the email explicitly reports a service failure.
2. **Check business impact (b):** Determine if the customer's business is affected.
3. **Verify workaround availability (c):** Confirm if no workaround is available.
4. **Check for deadline (d):** Look for any stated deadline in the email.
5. **Identify executive sender (e):** Check if the sender is an executive.
6. **Check urgent request (f):** Determine if the sender explicitly asks for urgent or immediate action.
7. **Evaluate conditions in order:**
   - If a, b, and c are all true → assign P0
   - Else if (d AND e) OR (d AND f) → assign P1
   - Else if f is true → assign P2
   - Else → default to P3

## Cautions
- Requires exact fact matching (e.g., explicit "no workaround" language).
- May need clarification on ambiguous deadlines.
- Must follow strict condition evaluation order.
- Executive sender (e) might have overriding influence in some cases, but this requires further validation.
- Default to P3 unless all conditions explicitly require a higher priority.

Current observations and environment feedback always override this skill.