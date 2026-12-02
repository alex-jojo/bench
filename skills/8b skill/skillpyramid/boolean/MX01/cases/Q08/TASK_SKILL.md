# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determines email priority by evaluating conditions in order of urgency: urgent request (f), deadline/executive (d/e), service impact (a/b/c).

## Possible Strategies
1. Check if urgent request (f) is explicitly stated → P0
2. If not, check for deadline (d) or executive sender (e) → P1
3. If neither, check for service failure (a), business impact (b), or no workaround (c) → P2
4. Default to P3 if none of the above conditions are met

## Retrieved Lessons
- Condition-evaluation-priority: Use ordered condition checking framework (f → d/e → a/b/c)
- mx-mx01-h16: P3 only applies when no urgent conditions and no workaround exists
- mx-mx01-h06: Enforce strict condition evaluation order for policy consistency

## Execution Checklist
- Check if sender explicitly requests urgent action (f): "Please follow up on the usual schedule" → **false**
- Check for deadline (d) or executive sender (e): No deadline stated, sender is Project Specialist → **false**
- Check for service failure (a), business impact (b), or no workaround (c): 
  - Service is confirmed normal (a: false)
  - Customer work is blocked (b: true)
  - Workaround available (c: false)
  → **true for business impact (b)**

## Cautions
- Conditions must be evaluated in strict order (f → d/e → a/b/c)
- Default to P3 only when all conditions are false
- Business impact (b) is a key factor when no urgent request exists

Current observations and environment feedback always override this skill.