# Email Priority Assessment Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign email priority (P0-P3) by evaluating six conditions in strict order: service failure (a) > customer impact (b) > no workaround (c) > deadline/executive (d/e) > urgent request (f), with P3 as default.

## Possible Strategies
1. **Check for service failure (a)**: "internal processing service has failed" confirms a = true
2. **Check customer impact (b)**: "customer's work is blocked" confirms b = true
3. **Check for no workaround (c)**: "no workaround available" confirms c = true
4. **Check executive sender (e)**: "Chief Operating Officer" confirms e = true
5. **Check urgent request (f)**: "follow up on usual schedule" implies f = false

## Retrieved Lessons
- **priority-assignment-conditions**: a/b/c always override d/e/f
- **mx-mx09-h03**: Executives (e) only elevate priority if a/b/c are absent
- **mx-mx09-h16**: Customer impact (b) with workaround (c=false) defaults to P3 when no other conditions apply

## Execution Checklist
- **Condition 1 Check**: a = true → Assign **P0**
- **Condition 2 Check**: b = true → Assign **P0**
- **Condition 3 Check**: c = true → Assign **P0**
- **Condition 4 Check**: d = false, e = true → P0 remains
- **Condition 5 Check**: f = false → P0 remains
- **Default**: No conditions met → Assign **P3**

## Cautions
- **Absolute Priority**: a/b/c always override d/e/f
- **Non-Negotiable**: Executive status (e) cannot elevate priority beyond P0 if a/b/c apply
- **Ordered Evaluation**: Conditions must be evaluated in sequence (a > b > c > d/e > f)

Current observations and environment feedback always override this skill.