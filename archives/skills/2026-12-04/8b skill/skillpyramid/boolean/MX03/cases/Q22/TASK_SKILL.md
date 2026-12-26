# Email Priority Assessment Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) by evaluating service failure, customer impact, deadlines, and sender authority according to organizational policy.

## Possible Strategies
1. Check for service failure (a) and customer impact (b) together
2. Verify if no workaround (c) is available
3. Detect stated deadlines (d) or urgent requests (f)
4. Identify executive sender (e)
5. Apply priority mapping based on first true condition

## Retrieved Lessons
- **No workaround (c)** alone triggers **P1** (MX-mx03-h10)
- **Service failure (a)** with **deadline (d)** would trigger **P0** (MX-mx03-h16)
- **Executive sender (e)** without **urgent request (f)** does not elevate priority beyond **P1** (MX-mx03-h10)
- **Deadline (d)** only matters if earlier conditions are false (condition-priority-mapping-schema)

## Execution Checklist
1. **Check for no workaround (c)**: "There is currently no workaround available" → **True**
2. **Evaluate Condition 1**: `(a AND b) OR c` → `False AND True OR True` → **True**
3. **Check for deadline (d)**: "delivery must be completed by 09:00 on November 10" → **True**
4. **Check for urgent request (f)**: "Please follow up on the usual schedule" → **False**
5. **Check for executive sender (e)**: "Chief Operating Officer" → **True**
6. **Apply priority mapping**: 
   - Condition 1 (c) → **P1**
   - Deadline (d) would elevate to **P0** if Condition 1 were false
   - Executive (e) without urgent request (f) does not override Condition 1

## Cautions
- Deadline (d) only overrides if earlier conditions are false
- Executive sender (e) requires urgent request (f) to trigger P2
- Service failure (a) and customer impact (b) must both be true for Condition 1
- Always verify the first true condition in the ordered evaluation

Current observations and environment feedback always override this skill.