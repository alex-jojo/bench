# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determines email priority (P0-P3) by evaluating service failure, customer impact, deadlines, and sender authority in sequence according to organizational policy.

## Possible Strategies
1. Check if the email reports a service failure (a) and customer impact (b) OR no workaround (c) → P0
2. If false, check if deadline (d) AND executive sender (e) OR urgent request (f) → P1
3. If false, check if executive sender (e) OR urgent request (f) → P2
4. Default to P3 if all conditions are false

## Retrieved Lessons
- Uses standardized condition-evaluation logic from condition-evaluation-logic
- Prioritizes conditions in strict sequence: (a AND b) OR c → (d AND e) OR f → e OR f → default P3
- Maintains priority mapping: P0 > P1 > P2 > P3

## Execution Checklist
- Check if (service failure AND customer impact) OR no workaround → P0
- If false, check if (deadline AND executive sender) OR urgent request → P1
- If false, check if executive sender OR urgent request → P2
- If all conditions false, default to P3

## Cautions
- Conditions must be evaluated in strict sequence
- Executive sender (e) and urgent request (f) are separate conditions
- Deadline (d) is treated as urgent even without executive sender
- Default to P3 only when all conditions are explicitly false

Current observations and environment feedback always override this skill.