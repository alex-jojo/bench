# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign priority (P0-P3) based on service failure, executive sender, deadlines, and business impact using ordered conditions.

## Possible Strategies
1. Check for executive sender (e) or service failure (a) first (P0 trigger)
2. If no P0 trigger, check for deadline (d) or urgent request (f) (P2)
3. If neither, check business impact (b) or no workaround (c) (P1)
4. Default to P3 if none apply

## Retrieved Lessons
- **executive-or-service-failure-p0**: P0 if sender is executive (e) or service failure (a)
- **mx09-h17-deadline-priority**: Deadline (d) assigns P2 unless overridden by e/a
- **check-executive-or-service-failure**: Core P0 evaluation with executive/service failure check

## Execution Checklist
1. **Check executive sender (e)**: Sender is "Chief Operating Officer" (e = true)
2. **Check service failure (a)**: "internal processing service has failed" (a = true)
3. **Check deadline (d)**: "We have not agreed on a delivery date" (d = false)
4. **Check business impact (b)**: "customer has confirmed their work is proceeding normally" (b = false)
5. **Check urgent request (f)**: "Please follow up on the usual schedule" (f = false)
6. **Check workaround (c)**: "workaround is available" (c = false)

## Cautions
- Executive sender (e) overrides all other factors
- Service failure (a) triggers P0 even with workaround (c)
- No deadline (d) or urgent request (f) affects priority when e/a is true
- Business impact (b) only matters if prior conditions fail

Current observations and environment feedback always override this skill.