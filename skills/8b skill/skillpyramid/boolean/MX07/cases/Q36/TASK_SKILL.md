# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on urgency, deadlines, business impact, and sender role.

## Possible Strategies
1. Check for explicit urgent request (f) first - triggers P0
2. If no urgent request, check for deadline (d) or executive sender (e) - triggers P1
3. If neither, check for business impact (b) or no workaround (c) - triggers P2
4. Default to P3 if none apply

## Retrieved Lessons
- **MX-mx07-h20**: Explicit urgent request (f) always triggers P0, overriding deadlines (d) or executive senders (e)
- **MX-mx07-h13**: Deadline (d) or urgent request (f) → P0; executive (e) or business impact (b) → P1; no workaround (c) → P2
- **MX-mx07-h16**: Business impact (b) triggers P0 even with deadlines (d) or urgent requests (f)

## Execution Checklist
1. **Check for urgent request (f)**: "This is urgent. Please act immediately" → **P0**
2. **Check for deadline (d)**: "delivery must be completed by 09:00 on November 10" → **P1**
3. **Check for business impact (b)**: "customer has confirmed that their work is blocked" → **P1**
4. **Check for no workaround (c)**: "no workaround available" → **P2**
5. **Check for executive sender (e)**: "sender is Project Specialist" → **P1**
6. **Default**: No urgent request, no deadline, no business impact, no workaround → **P3**

## Cautions
- Explicit urgency (f) always overrides other factors
- Deadline (d) and business impact (b) are secondary to urgency
- Executive sender (e) only matters if no higher-priority conditions are met
- Always verify "urgent" or "immediate" is explicitly stated

Current observations and environment feedback always override this skill.