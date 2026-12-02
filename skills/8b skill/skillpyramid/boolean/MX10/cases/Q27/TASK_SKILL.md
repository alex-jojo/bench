# Email Priority Assessment Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, business impact, deadlines, sender role, and urgency.

## Possible Strategies
1. Check for service failure (a) - triggers P0
2. Evaluate deadline (d) or executive sender (e) - triggers P1
3. Assess explicit urgent request (f) - triggers P2
4. Default to P3 if none of the above conditions apply

## Retrieved Lessons
- **Service failure (a)** always triggers P0 (MX-mx10-h06)
- **Deadline (d) or executive sender (e)** combination maps to P1 (MX-mx10-h09)
- **Urgent request (f) with no workaround (c)** requires P2 (MX-mx10-h03)
- **Deadline (d) takes precedence over urgent request (f)** (MX-mx10-h02)

## Execution Checklist
1. **Check for service failure (a)**: 
   - If true → **P0**
2. **If service failure is false, check for deadline (d) or executive sender (e)**:
   - If true → **P1**
3. **If deadline/executive is false, check for explicit urgent request (f)**:
   - If true → **P2**
4. **If all conditions false**: 
   - Default to **P3**

## Cautions
- **Service failures (a)** always override other conditions
- **Deadline (d) takes precedence over urgent request (f)**
- **Executive sender (e)** only triggers P1 when combined with deadline (d)
- **No workaround (c)** only affects priority if service failure (a) is false

Current observations and environment feedback always override this skill.