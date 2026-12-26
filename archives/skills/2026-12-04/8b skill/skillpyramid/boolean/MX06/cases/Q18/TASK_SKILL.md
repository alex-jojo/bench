# Email Priority Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Applies standardized condition-evaluation logic to determine email priority levels (P0-P3) based on service failure, customer impact, and urgent request conditions.

## Possible Strategies
Evaluate conditions in sequence: 
1. Check if (service failure AND customer impact) OR no workaround → P0
2. If false, check if (deadline AND executive sender) OR urgent request → P1
3. If false, check if executive sender OR urgent request → P2
4. Default to P3 if all conditions are false

## Retrieved Lessons
- Uses (a AND b) OR c for P0 determination
- Prioritizes deadlines with executive involvement or explicit urgency for P1
- Assigns P2 for executive sender or urgent request without service failure
- Defaults to P3 when no conditions apply

## Execution Checklist
- Check if service failure (a) and customer impact (b) are both true OR no workaround (c) available → P0
- If false, check if deadline (d) with executive sender (e) OR urgent request (f) → P1
- If false, check if executive sender (e) OR urgent request (f) → P2
- If all conditions false, assign default P3

## Cautions
- Prioritize service failure and customer impact over deadlines unless explicitly stated
- Avoid assuming urgency from deadlines alone; require explicit request or executive involvement
- Verify all conditions against the email content before final assignment
- The sender's role (Project Specialist) and "follow usual schedule" instruction negate executive urgency

Current observations and environment feedback always override this skill.