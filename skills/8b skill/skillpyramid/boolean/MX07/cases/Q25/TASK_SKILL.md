# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, deadlines, and sender role according to organizational policy.

## Possible Strategies
1. Check for explicit deadline (d) or urgent request (f) first
2. If not, evaluate executive sender (e) or business impact (b)
3. If not, check for no workaround (c)
4. Default to P3 if none apply

## Retrieved Lessons
- **Deadline/urgency priority**: Emails with stated deadlines (d) or explicit urgent requests (f) are prioritized as P0, overriding other factors (MX-mx07-h13, MX-mx07-h20)
- **Customer impact**: Blocked customer work (b) triggers P0 if no higher conditions apply (MX-mx07-h16)
- **Executive sender**: Executive senders (e) trigger P1 if no higher conditions apply (MX-mx07-h19)
- **Workaround absence**: No workaround (c) triggers P2 if no higher conditions apply (MX-mx07-h10)

## Execution Checklist
1. **Check for deadline (d)**: "delivery must be completed by 09:00 on November 10" → ✅ True
2. **Check for urgent request (f)**: "Please follow up on the usual schedule" → ❌ False (no explicit urgency)
3. **Check for executive sender (e)**: "Project Specialist" → ❌ False
4. **Check for customer impact (b)**: "customer has confirmed that their work is blocked" → ✅ True
5. **Check for no workaround (c)**: "There is currently no workaround available" → ✅ True

## Cautions
- Always prioritize deadlines (d) over customer impact (b) when both are present
- Verify that "urgent" or "immediate" is explicitly stated for condition f
- The presence of a deadline (d) alone is sufficient for P0 regardless of other factors
- Ensure condition order is strictly followed as defined in organizational policy

Current observations and environment feedback always override this skill.