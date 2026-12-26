# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using condition evaluation hierarchy: service failure + business impact + no workaround → P0; deadline + executive sender + urgent request → P1; default to P3.

## Possible Strategies
1. Check for service failure (a), business impact (b), and no workaround (c) to assign P0
2. If not, check for deadline (d), executive sender (e), or urgent request (f) to assign P1
3. Default to P3 if none apply

## Retrieved Lessons
- When a, b, and c are all true, assign P0 regardless of other factors (MX-mx04-h02)
- Deadline (d) takes precedence over urgent request (f) when determining P1 (MX-mx04-h04)
- Default to P3 only when all conditions (a-f) are false (priority-evaluation-framework)

## Execution Checklist
1. Check if service failure (a), business impact (b), and no workaround (c) are all true
   - If true: Assign P0
2. If not, check if any of the following are true:
   - Deadline stated (d)
   - Sender is executive (e)
   - Urgent action requested (f)
   - If true: Assign P1
3. If none of the above conditions are met:
   - Assign default P3

## Cautions
- Requires explicit condition matching (e.g., "workaround available" explicitly negates c)
- Assumes standard priority mapping where P0 > P1 > P3
- May need feedback iteration for edge cases with ambiguous conditions
- Sender role (executive) must be explicitly stated to trigger e

Current observations and environment feedback always override this skill.