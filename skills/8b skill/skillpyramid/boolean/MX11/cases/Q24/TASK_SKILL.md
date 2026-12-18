# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns priority (P0, P1, P2, P3) based on service failure, customer impact, executive sender, or urgent request.

## Possible Strategies
1. Check if service failure (a) and customer impact (b) are both true → P0
2. If not, check if sender is executive (e) or urgent request (f) → P2
3. If no deadline (d) and no executive/urgent request → P3
4. If deadline (d) exists → P1

## Retrieved Lessons
- mx-email-priority-check: Executive urgency (e/f) triggers P2 when higher conditions (a/b) are false
- priority-assessment: No workaround (c) overrides other conditions for P0
- mx-priority-check: Deadline (d) and customer impact (b) influence P1/P2 decisions

## Execution Checklist
1. **Check service failure (a)**: "internal processing service has failed" → **True**
2. **Check customer impact (b)**: "customer has confirmed their work is proceeding normally" → **False**
3. **Check no workaround (c)**: "no workaround available" → **True**
4. **Check deadline (d)**: "no delivery date or completion deadline" → **False**
5. **Check executive sender (e)**: "sender is Chief Operating Officer" → **True**
6. **Check urgent request (f)**: "This is urgent. Please act immediately" → **True**

## Cautions
- P0 takes precedence over all other conditions
- Executive urgency (e/f) only applies when a/b are false
- No workaround (c) overrides other conditions for P0
- Deadline (d) and customer impact (b) are secondary to a/c/e/f

Current observations and environment feedback always override this skill.