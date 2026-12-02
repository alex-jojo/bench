# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine email priority (P0-P3) by evaluating conditions in order of urgency: urgent request (f), deadline/executive (d/e), service impact (a/b/c).

## Possible Strategies
1. Check for explicit urgent request (f) - "This is urgent. Please act immediately..."
2. If not urgent, check for deadline (d) or executive sender (e)
3. If neither, evaluate service failure (a), business impact (b), or workaround availability (c)
4. Default to P3 if none of the above conditions are met

## Retrieved Lessons
- Use standardized condition evaluation order: f → d/e → a/b/c
- Executive sender (e) and deadline (d) are separate condition branches
- Workaround availability (c) only applies after checking higher-priority conditions
- Default P3 applies only when all conditions (a/b/c) are false

## Execution Checklist
- Check if sender explicitly requests urgent action (f): "This is urgent. Please act immediately..." → P0
- If no urgent request, check for deadline (d) or executive sender (e): sender is executive (e) → P1
- If neither, check for service failure (a), business impact (b), or no workaround (c): customer work blocked (b) → P2
- If none of the above, default to P3

## Cautions
- Conditions must be evaluated in strict order
- Executive sender (e) and deadline (d) are separate condition branches
- Workaround availability (c) only applies after checking higher-priority conditions
- Default P3 applies only when all conditions (a/b/c) are false

Current observations and environment feedback always override this skill.