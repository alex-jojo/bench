# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority into P0-P3 based on service failure, customer impact, deadlines, executive senders, and urgent requests using organizational policy.

## Possible Strategies
1. Check for service failure (a) → P0
2. If not, check for customer impact (b) and no workaround (c) → P1
3. If not, check for deadline (d), executive (e), or urgent request (f) → P2
4. Default to P3 if none apply

## Retrieved Lessons
- **evaluate-priority-conditions**: Use ordered condition checking with strict priority: service failure > customer impact + no workaround > deadline/executive/urgent
- **mx08-h01**: Executive senders (e) only influence priority when earlier conditions (a/b/c/d) are false
- **mx-mx08-h16**: Deadlines (d) are secondary to service failures (a) and customer impact (b)

## Execution Checklist
1. **Check service failure (a)**: "internal processing service is running normally" → **false**
2. **Check customer impact (b) AND no workaround (c)**: 
   - "customer's work is proceeding normally" → **false** for b
   - "no workaround available" → **true** for c
   - **Combined**: false AND true = **false**
3. **Check deadline (d), executive (e), or urgent request (f)**: 
   - "no delivery date or completion deadline" → **false** for d
   - "Project Specialist" → **false** for e
   - "follow up on usual schedule" → **false** for f
   - **Combined**: false OR false OR false = **false**
4. **Default to P3**: All conditions false → **P3**

## Cautions
- Assumes standard organizational policy; may need adjustment for custom rules
- Executive status (e) and urgent requests (f) only influence priority if earlier conditions are false
- Deadlines (d) are secondary to service failures (a) and customer impact (b)

Current observations and environment feedback always override this skill.