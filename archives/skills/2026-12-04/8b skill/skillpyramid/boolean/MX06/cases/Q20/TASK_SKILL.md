# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determines email priority (P0-P3) by sequentially evaluating service failure, customer impact, deadline, executive sender, and urgent request conditions.

## Possible Strategies
1. Identify service failure (a) and customer impact (b) for P0
2. Check deadline (d) and executive sender (e) or urgent request (f) for P1/P2
3. Use default P3 if no conditions are met

## Retrieved Lessons
- Standardized condition-evaluation logic from condition-evaluation-logic ensures consistent priority mapping
- Priority sequence follows: P0 > P1 > P2 > P3
- Conditions must be evaluated in strict order as defined

## Execution Checklist
- Check if (a AND b) OR c → Assign P0
- If false, check if (d AND e) OR f → Assign P1
- If false, check if e OR f → Assign P2
- If all false, assign default P3

## Cautions
- Conditions must be evaluated in strict sequence
- Default P3 only applies when all conditions are false
- Priority mapping follows: P0 > P1 > P2 > P3
- Urgent requests (f) take precedence over deadlines (d) when conditions are met

Current observations and environment feedback always override this skill.