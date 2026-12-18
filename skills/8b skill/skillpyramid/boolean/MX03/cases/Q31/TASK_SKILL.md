# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency into P0-P3 based on service failure, customer impact, deadlines, and urgent requests using organizational policy.

## Possible Strategies
1. Check for service failure (a) - highest priority (P0)
2. Evaluate business impact (b) with workaround (c) or deadline (d) - medium priority (P1)
3. Check for executive sender (e) or urgent request (f) - moderate priority (P2)
4. Default to lowest priority (P3) if none apply

## Retrieved Lessons
- Use condition-evaluation-priority logic for core priority mapping
- Override to P1 when both deadline (d) and urgent request (f) are true
- Treat deadline (d) as separate factor in condition 2

## Execution Checklist
- Check if service failure is reported (a) → P0
- If not, check if (customer impact (b) AND workaround available (c)) OR deadline (d) → P1
- If not, check if executive sender (e) OR urgent request (f) → P2
- If none apply, default to P3

## Cautions
- Deadline (d) only affects priority if prior conditions are false
- "Follow usual schedule" negates urgent request (f)
- Workaround availability (c) reduces priority even with business impact (b)

Current observations and environment feedback always override this skill.