# Email Priority Hierarchical Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign priority (P0-P3) to emails using a strict hierarchical evaluation of service failure, business impact, deadlines, and sender urgency, with higher conditions overriding lower ones.

## Possible Strategies
Evaluate conditions in strict order: 
1. Check for P0: Service failure (a) AND business impact (b) AND no workaround (c)
2. Check for P1: Deadline (d) AND executive sender (e)
3. Check for P2: Business impact (b) AND no workaround (c)
4. Default to P3 if none of the above conditions are met

## Retrieved Lessons
- **hierarchical-email-priority-evaluation**: Confirms strict hierarchical evaluation with P0 > P1 > P2 > P3
- **email-priority-determination**: Validates condition precedence rules (a+b+c → P0, b/c/d → P1, e/f → P2)
- **MX-mx04-h10**: Highlights executive sender (e) overriding urgency without deadline (d)

## Execution Checklist
1. **Check for P0**: 
   - Confirm service failure (a) is true
   - Confirm business impact (b) is true
   - Confirm no workaround (c) is true
   - If all true → assign **P0**

2. **Check for P1**:
   - Confirm deadline (d) is true
   - Confirm sender is executive (e) is true
   - If both true → assign **P1**

3. **Check for P2**:
   - Confirm business impact (b) is true
   - Confirm no workaround (c) is true
   - If both true → assign **P2**

4. **Default to P3**:
   - If none of the above conditions are met → assign **P3**

## Cautions
- Conditions must be evaluated in **strict order**: P0 > P1 > P2 > P3
- Deadlines (d) must be **explicitly stated** to trigger P1
- Sender urgency (e) is only relevant if **not requesting usual schedule** (f is false)
- **P0 overrides all other conditions** if met
- **P1 overrides P2** if met first
- **Default P3** only applies when **no conditions** (a-f) are met

Current observations and environment feedback always override this skill.