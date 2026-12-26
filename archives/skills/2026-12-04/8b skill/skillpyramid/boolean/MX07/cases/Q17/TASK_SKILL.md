# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority as P0-P3 based on service failure, business impact, deadlines, and sender role.

## Possible Strategies
1. Check for explicit deadline (d) or urgent request (f) - prioritize P0
2. If no deadline/urgency, check for executive sender (e) or business impact (b) - prioritize P1
3. If no executive/business impact, check for no workaround (c) - prioritize P2
4. Default to P3 if none of the above conditions apply

## Retrieved Lessons
- **Deadline/urgent request (d or f)**: Prioritize P0 regardless of other factors (MX-mx07-h13, MX-mx07-h20)
- **Executive sender (e)**: Triggers P1 if no higher priority conditions (MX-mx07-h19)
- **Business impact (b)**: Triggers P1 if no higher priority conditions (MX-mx07-h10)
- **No workaround (c)**: Triggers P2 if no higher priority conditions (MX-mx07-h19)

## Execution Checklist
1. **Check for explicit deadline (d)**: "delivery must be completed by 09:00 on November 10" → **True**
2. **Check for urgent request (f)**: "Please follow up on the usual schedule" → **False**
3. **Check for executive sender (e)**: Sender is Chief Operating Officer → **True**
4. **Check for business impact (b)**: "customer's work is proceeding normally" → **False**
5. **Check for no workaround (c)**: "workaround is available" → **False**

## Cautions
- Prioritize **P0** for any stated deadline (d) or explicit urgent request (f)
- Deadline (d) takes precedence over executive sender (e) or business impact (b)
- Verify that deadlines are explicitly stated in the email body
- Ensure no higher priority conditions are met before applying lower priority rules

Current observations and environment feedback always override this skill.