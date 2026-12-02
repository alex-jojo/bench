# Email Priority Evaluation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine email priority (P0-P3) by evaluating urgent requests, deadlines, service impacts, and sender authority according to organizational policy.

## Possible Strategies
1. Check for explicit urgent request (f) - highest priority
2. Evaluate deadline (d) or executive sender (e) - medium priority
3. Assess service failure (a), business impact (b), or no workaround (c) - lower priority
4. Default to P3 if no conditions apply

## Retrieved Lessons
- Condition-evaluation-priority: Use ordered condition checking (f > d/e > a/b/c)
- mx-mx01-h16: Set P3 only when no urgent conditions and no workaround exists
- mx-mx01-h06: Enforce strict condition evaluation order
- mx-mx01-h09: P0 overrides other conditions when urgent request (f) is present

## Execution Checklist
- Check if sender explicitly requests urgent action (f): "This is urgent. Please act immediately..." → **True**
- If not, check for deadline (d) or executive sender (e): No deadline mentioned, sender is executive → **False**
- If neither, check for service failure (a), business impact (b), or no workaround (c): Service normal, no impact, workaround available → **False**
- Default to P3 only if all conditions fail: **False** (f is true)

## Cautions
- Conditions must be evaluated in strict order (f > d/e > a/b/c)
- Executive sender (e) only triggers P1 if f is false
- Service impact (a/b/c) only applies when higher priority conditions are absent
- Explicit urgent request (f) overrides all other conditions

Current observations and environment feedback always override this skill.