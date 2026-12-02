# Email Priority Determination Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns priority (P0-P3) to emails based on service failure, business impact, deadlines, executive involvement, and urgent requests using a hierarchical condition evaluation schema.

## Possible Strategies
1. **Check for highest-priority conditions**:
   - **P0**: If service failure (a), business impact (b), or no workaround (c) is explicitly stated.
   - **P1**: If deadline (d) is stated **and** sender is an executive (e).
   - **P2**: If sender explicitly requests urgent action (f).
2. **Default to P3** if none of the above conditions are met.

## Retrieved Lessons
- **Deadline + Executive Role (d AND e)**: Triggers P1 even without service failure or urgent requests (MX-mx05-h04).
- **Deadline Alone (d)**: Does not elevate priority unless combined with executive involvement (MX-mx05-h06).
- **Executive Sender (e)**: Defaults to P2 if no other conditions are met (MX-mx05-h01).
- **Urgent Request (f)**: Overrides all conditions if explicitly stated (email-priority-determination-framework).

## Execution Checklist
1. **Check for service failure (a), business impact (b), or no workaround (c)**:
   - If any is true → **Assign P0**.
2. **If no P0 conditions**:
   - Check if **deadline (d) AND executive sender (e)** → **Assign P1**.
3. **If no P1 conditions**:
   - Check if **explicit urgent request (f)** → **Assign P2**.
4. **If all conditions false**:
   - **Assign P3** (no critical conditions met).

## Cautions
- **Strict condition order**: P0 > P1 > P2 > P3. Prioritize service failure/business impact over deadlines/executives.
- **Deadline alone**: Does not trigger P0 unless combined with a or b. However, deadline + executive (d AND e) triggers P1.
- **Executive sender (e)**: Defaults to P2 if no other conditions are met, but overrides to P1 if combined with deadline (d).
- **Urgent request (f)**: Overrides all conditions if explicitly stated, even if other factors (e.g., deadlines) exist.

Current observations and environment feedback always override this skill.