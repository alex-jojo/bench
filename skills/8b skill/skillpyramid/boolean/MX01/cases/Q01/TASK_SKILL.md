# Priority Determination via Condition-Based Ordering

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns email priority based on a predefined condition hierarchy that prioritizes urgency, deadlines, and critical factors over other considerations.

## Possible Strategies
Evaluate conditions in order of urgency: explicit urgency request (f) > stated deadline (d) > no workaround (c) > executive sender (e) > business impact (b) > service failure (a). Default to P3 if all conditions are false.

## Retrieved Lessons
- **Deadline Priority**: Stated deadlines (d) trigger P0 if urgency (f) is absent, overriding business impact (b) and service failure (a) when applicable.
- **Executive Sender**: Executive status (e) only elevates priority if combined with explicit urgency (f) or critical conditions like deadlines (d) and no workaround (c).
- **Business Impact**: Customer business impact (b) is secondary to deadlines (d) and urgency (f) but can justify P0 when combined with no workaround (c) and executive sender (e).

## Execution Checklist
1. **Check for explicit urgency (f)**: Does the email contain phrases like "urgent request" or "act immediately"? If true → **P0**.
2. **Check for stated deadlines (d)**: Is a specific deadline (e.g., "delivery by 09:00 on November 10") explicitly mentioned? If true → **P0**.
3. **Check for no workaround (c)**: Does the email state "no alternative solutions" or similar? If true → **P0**.
4. **Check for executive sender (e)**: Is the sender an executive (e.g., COO)? If true and higher conditions are false → **P1**.
5. **Check for customer impact (b)**: Is the customer's business blocked or disrupted? If true and higher conditions are false → **P1**.
6. **Check for service failure (a)**: Is there a reported system outage or failure? If true and higher conditions are false → **P2**.
7. **Default to P3**: If none of the above apply, assign **P3**.

## Cautions
- **Deadline Priority**: Deadlines (d) override business impact (b) even if both are true.
- **Executive Sender**: Executive status (e) only triggers urgency if combined with explicit request (f) or critical conditions.
- **Workaround Availability**: No workaround (c) takes precedence over deadlines (d) in priority determination.
- **Feedback Override**: Current observations and environment feedback always override this skill.

Current observations and environment feedback always override this skill.