# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, business impact, deadlines, sender role, and urgency.

## Possible Strategies
1. Check for explicit deadline (d) or urgent request (f) first
2. If not, assess business impact (b) or executive sender (e)
3. If not, evaluate workaround availability (c)
4. Default to P3 if none apply

## Retrieved Lessons
- **Deadline/urgent request (d OR f)**: Prioritize as **P0** (MX-mx07-h13, MX-mx07-h20)
- **Executive sender (e) or business impact (b)**: Prioritize as **P1** (MX-mx07-h16, MX-mx07-h10)
- **No workaround (c)**: Prioritize as **P2** (MX-mx07-h19)
- **Default**: P3 if all conditions fail (MX-mx07-h10)

## Execution Checklist
1. **Check for deadline (d)**: "delivery must be completed by 09:00 on November 10" → **True**
2. **Check for urgent request (f)**: "Please follow up on the usual schedule" → **False**
3. **Check business impact (b)**: "customer has confirmed that their work is blocked" → **True**
4. **Check executive sender (e)**: "Project Specialist" → **False**
5. **Check workaround (c)**: "workaround is available" → **False**

## Cautions
- Deadline (d) overrides all other factors
- "Follow usual schedule" explicitly negates urgent request (f)
- Business impact (b) is secondary to deadline (d)
- Workaround availability (c) only matters if no higher conditions apply

Current observations and environment feedback always override this skill.