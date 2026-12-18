# Email Priority Assignment Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign priority (P0-P3) to emails based on service failure, customer impact, deadlines, and sender role using organizational policy conditions.

## Possible Strategies
1. Check for service failure (a) and customer impact (b) first as they take precedence
2. Evaluate deadline (d) if earlier conditions are false
3. Check executive sender (e) or urgent request (f) if all prior conditions are false
4. Default to P3 if no conditions are met

## Retrieved Lessons
- When both service failure (a) and customer impact (b) are confirmed, prioritize as P0 (mx-mx10-h11)
- Customer blockage (b) or no workaround (c) warrants P2 unless overridden by higher priority conditions (mx-mx10-h03)
- Use strict condition evaluation order: a → b → c → d → e → f (condition-evaluation-for-priority-assignment)
- Deadline (d) only matters if earlier conditions are false
- Executive sender (e) and urgent request (f) do not override service failure (a)

## Execution Checklist
- Confirm service failure (a): "internal processing service has failed" ✅
- Verify customer impact (b): "customer has confirmed their work is blocked" ✅
- Check for no workaround (c): "currently no workaround available" ✅
- Identify deadline (d): "delivery must be completed by 09:00 on November 10" ✅
- Confirm sender role (e): "Chief Operating Officer" ✅
- Check for urgent request (f): "Please follow up on the usual schedule" ❌ (does not meet urgent action criteria)

## Cautions
- Prioritize P0 when both a and b are true regardless of other conditions
- Treat "follow usual schedule" as non-urgent (f=false)
- Deadline (d) only affects priority if a/b/c are false
- Executive sender (e) does not override service failure (a)
- Default to P3 only when all conditions (a-c) are false

Current observations and environment feedback always override this skill.