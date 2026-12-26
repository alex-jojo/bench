# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns priority (P0-P3) to emails using a hierarchical condition evaluation schema that prioritizes service failure/business impact over deadlines/executives, and urgent requests over all other conditions.

## Possible Strategies
1. **Check for highest-priority conditions**: 
   - If **(a OR b OR c)** is true → **P0** (Service failure, business impact, or no workaround)
   - If **(d OR e)** is true → **P1** (Deadline or executive sender)
   - If **f** is true → **P2** (Explicit urgent request)
2. **Default**: If none of the above → **P3** (No critical conditions met)

## Retrieved Lessons
- **Service Failure/Impact (a/b/c)**: Priority P0 if service failure (a), business impact (b), or no workaround (c) is present. 
- **Deadline/Executive (d/e)**: Priority P1 if deadline (d) or executive sender (e) is present without higher-priority conditions.
- **Urgent Request (f)**: Priority P2 if urgent request (f) is explicitly stated and no higher-priority conditions are met.
- **Default (P3)**: Assign P3 if no critical conditions are met.

## Execution Checklist
- **Check for service failure (a)**: "internal processing service has failed" → **a = true**
- **Check for business impact (b)**: "customer has confirmed their work is proceeding normally" → **b = false**
- **Check for no workaround (c)**: "no workaround available" → **c = true**
- **Check for deadline (d)**: "delivery must be completed by 09:00 on November 10" → **d = true**
- **Check for executive sender (e)**: "sender is Project Specialist" → **e = false**
- **Check for urgent request (f)**: "This is urgent. Please act immediately" → **f = true**

**Priority Decision**: 
- Condition 1: **(a OR b OR c)** → **true** (a and c are true). 
- **Assign P0** (Service failure and no workaround override other conditions).

## Cautions
- **Urgent request (f)** does not override P0 if service failure (a) or no workaround (c) is present.
- **Deadline (d)** alone does not elevate priority unless combined with service failure (a) or business impact (b).
- **Executive sender (e)** does not override P0 if service failure (a) or business impact (b) is present.

Current observations and environment feedback always override this skill.