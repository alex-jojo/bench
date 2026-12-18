# Email Priority Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, deadlines, and sender role according to organizational policy.

## Possible Strategies
1. Check for service failure (a) and customer impact (b) or no workaround (c) first
2. Evaluate explicit urgent requests (f) as P0 override
3. Check for deadlines (d) or executive sender (e) for P1
4. Default to P3 if no conditions apply

## Retrieved Lessons
- **detect-explicit-urgent-request**: Explicit urgent requests (f) trigger P0 priority
- **mx-mx07-h09**: Urgent requests override other conditions (f > a > b > c)
- **priority-evaluator**: Service failures (a) or urgent requests (f) trigger P0
- **mx07-h05-priority**: Urgent requests (f) override customer impact (b) and deadlines (d)

## Execution Checklist
1. **Check for explicit urgent request (f)**: 
   - Look for "urgent", "immediately", "act now", or "deadline" in email body
   - This email contains "delivery must be completed by 09:00" (deadline, d) but no explicit urgent request wording
   - **Result**: f = false

2. **Evaluate service failure (a) and customer impact (b)**:
   - "internal processing service has failed" (a = true)
   - "customer has confirmed that their work is blocked" (b = true)
   - **Condition**: (a AND b) = true
   - **Priority**: P0 (per policy: (a AND b) OR c → P0)

3. **Check for deadline (d) or executive sender (e)**:
   - "delivery must be completed by 09:00 on November 10" (d = true)
   - Sender is "Project Specialist" (e = false)
   - **Priority**: P1 (d → P1), but overridden by earlier P0 condition

4. **Default to P3**:
   - Only applicable if all conditions fail

## Cautions
- Explicit urgent request (f) always overrides other conditions
- Service failure (a) and customer impact (b) together trigger P0
- Deadline (d) is secondary unless no higher conditions apply
- Sender role (e) only affects priority if no other conditions are met

Current observations and environment feedback always override this skill.