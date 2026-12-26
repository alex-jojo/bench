# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, business impact, deadlines, and sender authority.

## Possible Strategies
1. Check for service failure (a) and business impact (b) or no workaround (c) for P0
2. Verify deadline (d) for P1
3. Confirm executive sender (e) and urgent request (f) for P2
4. Default to P3 if none of the above conditions are met

## Retrieved Lessons
- **No workaround (c)** alone triggers P0, but **deadline (d)** overrides other factors (MX-mx03-h10)
- **Deadline (d)** directly maps to P1 regardless of other conditions (MX-mx03-h15)
- **Executive (e) + urgent request (f)** combination triggers P2, but is secondary to deadlines (MX-mx03-h16)
- **Urgent request (f)** without deadline (d) still requires checking all conditions in order (MX-mx03-h05)

## Execution Checklist
1. **Check for service failure (a) and business impact (b) or no workaround (c)**:
   - Is there a service failure? (a = false)
   - Is the customer's business affected? (b = true)
   - Is there no workaround available? (c = false)
   - Condition 1: (a AND b) OR c → false

2. **Verify deadline (d)**:
   - Is there a stated deadline? (d = true - "delivery must be completed by 09:00 on November 10")
   - Condition 2: d → true

3. **Confirm executive sender (e) and urgent request (f)**:
   - Is the sender an executive? (e = true)
   - Is there an explicit urgent request? (f = true)
   - Condition 3: e AND f → true (but condition 2 already triggered)

4. **Default to P3**:
   - If all conditions are false, use default P3

## Cautions
- Prioritize conditions in exact order: condition 1 > condition 2 > condition 3
- Deadline (d) always overrides executive urgency (e AND f) in priority hierarchy
- Explicit urgent requests (f) are critical but secondary to deadlines
- Verify all conditions in sequence - previous conditions take precedence even if later conditions are true

Current observations and environment feedback always override this skill.