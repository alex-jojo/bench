# Email Priority Assessment Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) by evaluating six conditions in order, assigning priority based on the first true condition.

## Possible Strategies
1. Check for service failure (a), customer impact (b), or no workaround (c) first
2. If any of a/b/c are true, assign P0 immediately
3. If no a/b/c, check for deadline (d) or executive sender (e) for P1
4. If no a/b/c/d/e, check for urgent request (f) for P2
5. Default to P3 if none of the conditions apply

## Retrieved Lessons
- Use priority-assignment-conditions as the core evaluation framework
- Service failure (a), customer impact (b), and no workaround (c) always override other factors
- Executive sender (e) and urgent request (f) are secondary conditions
- Deadline (d) is a secondary factor after a/b/c

## Execution Checklist
1. **Check Service Failure**: "internal processing service has failed" → ✅ True (a)
2. **Check Customer Impact**: "customer has confirmed that their work is blocked" → ✅ True (b)
3. **Check Workaround**: "no workaround available" → ✅ True (c)
4. **Check Deadline**: "delivery must be completed by 09:00 on November 10" → ✅ True (d)
5. **Check Executive**: "Chief Operating Officer" → ✅ True (e)
6. **Check Urgency**: "This is urgent. Please act immediately" → ✅ True (f)

## Cautions
- Always prioritize a/b/c over d/e/f
- Verify all conditions before final assignment
- Ensure email content fully matches the stated facts
- No command execution needed - this is a classification task

Current observations and environment feedback always override this skill.