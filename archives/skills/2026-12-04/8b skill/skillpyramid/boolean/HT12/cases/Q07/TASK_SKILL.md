# Hotel Selection Policy Based on Travel Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy conditions, including meeting times, arrival methods, stay duration, and first visit status.

## Possible Strategies
1. Evaluate conditions a (early meeting), b (train arrival), c (three nights) in priority order.
2. If none are true, use the default selection based on arrival time and first visit status.

## Retrieved Lessons
- When conditions a, b, c are false, default selection considers arrival time (d) and first visit (e) status.
- Arrival after 22:00 (d = true) and first visit (e = true) trigger exclusion of Qinglan Hotel in some scenarios, but default logic may vary.

## Execution Checklist
1. **Check meeting time**: The first meeting starts at 09:10 (condition a = false).
2. **Verify intercity transport**: Arrived by car (condition b = false).
3. **Confirm stay duration**: 2 consecutive nights (condition c = false).
4. **Evaluate arrival time**: Arrived at 23:10 (d = true).
5. **Check first visit**: This is the lead guest's first visit (e = true).
6. **Determine default**: Since a, b, c are false, use default logic. Arrival after 22:00 and first visit status suggest Qinglan Hotel is excluded in some cases, but default selection may prioritize it when no other conditions apply.

## Cautions
- Default selection is ambiguous without explicit policy guidance.
- Ensure all conditions are evaluated in the correct order (a → b → c).
- Arrival time (d) and first visit (e) may influence default selection but are not explicitly mapped to a hotel in the task structure.

Current observations and environment feedback always override this skill.