# Email Priority Assessment Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns P0-P3 priority based on six conditions in strict order: service failure (a) > customer impact (b) > no workaround (c) > deadline/executive (d/e) > urgent request (f). Defaults to P3 if all conditions are false.

## Possible Strategies
1. Check if service failure (a) is reported
2. Check if customer business is affected (b)
3. Check if no workaround exists (c)
4. If all false, check for deadline (d), executive sender (e), or urgent request (f)
5. Assign P0-P3 based on first true condition

## Retrieved Lessons
- **priority-assignment-conditions**: Evaluates all six facts in order, with a/b/c always overriding d/e/f
- **mx-mx09-h03**: Urgent request (f) triggers P2 if a/b/c/d/e are false
- **mx-mx09-h16**: Customer impact (b) with workaround (c) defaults to P3

## Execution Checklist
- **Check Condition 1**: Is service failure (a) reported?  
  - Email states: "internal processing service is running normally" → **False**
- **Check Condition 2**: Is customer business affected (b)?  
  - Email states: "customer's work is proceeding normally" → **False**
- **Check Condition 3**: Is no workaround available (c)?  
  - Email states: "workaround is available" → **False**
- **Check Condition 4**: Is deadline (d) stated or sender executive (e)?  
  - No deadline mentioned, sender is Project Specialist → **False**
- **Check Condition 5**: Is urgent request (f) present?  
  - Email states: "This is urgent. Please act immediately" → **True**
- **Assign Priority**: Since f is true and all prior conditions are false → **P2**

## Cautions
- Urgent request (f) only triggers P2 if all prior conditions (a-c) are false
- Executive sender (e) has lower priority than urgent request (f) in default evaluation
- Always verify conditions in strict order (a > b > c > d/e > f)

Current observations and environment feedback always override this skill.