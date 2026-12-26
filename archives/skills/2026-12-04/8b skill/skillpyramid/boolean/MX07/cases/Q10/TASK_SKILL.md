# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority into P0 (most urgent) to P3 (least urgent) based on organizational policy.

## Possible Strategies
Evaluate conditions in order of urgency: explicit urgency (f) > customer impact (b) > service failure (a). Default to P3 if none apply.

## Retrieved Lessons
- **Explicit urgency (f)**: Emails with "urgent" or "immediate" requests trigger **P0** (MX-mx07-h20).
- **Customer impact (b)**: Blocked customer work without urgency triggers **P1** (MX-mx07-h10).
- **Service failure (a)**: Service issues without urgency or impact trigger **P2** (MX-mx07-h19).
- **Deadline (d)**: Deadlines without urgency trigger **P1** (MX-mx07-h13).

## Execution Checklist
1. **Check for explicit urgency (f)**: Look for phrases like "urgent" or "immediate" in the email body.
2. **Check for customer impact (b)**: Verify if the customer's work is blocked or business is affected.
3. **Check for service failure (a)**: Confirm if the service is down or malfunctioning.
4. **Check for deadline (d)**: Identify if a specific completion date is mentioned.
5. **Check for executive sender (e)**: Confirm if the sender holds an executive role.
6. **Default to P3**: If none of the above conditions apply.

## Cautions
- **Urgency overrides other factors**: Explicit urgency (f) always triggers P0, even if other conditions like deadlines (d) or executive status (e) are present.
- **Avoid misinterpreting urgency**: Ensure "urgent" or "immediate" is explicitly stated; vague language may not qualify.
- **Prioritize clarity**: If conditions overlap (e.g., both f and b are true), prioritize f for P0.

Current observations and environment feedback always override this skill.