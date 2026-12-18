# Hotel Selection Based on Condition Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate hotel by evaluating conditions a (meeting time), b (arrival mode), and c (nights) in priority order. Applies the first true condition's mapping. If all are false, uses the default based on d, e, f.

## Possible Strategies
1. Evaluate condition a: Check if meeting starts strictly before 09:00 on check-in day
2. Evaluate condition b: Verify if lead guest arrived via train (intercity leg)
3. Evaluate condition c: Confirm 3 consecutive nights booking
4. If all conditions false, apply default selection based on first-time visit (e) and group size (f)

## Retrieved Lessons
- When condition c (3 consecutive nights) is the first true condition, select Hechuan Hotel
- Train arrivals (condition b) also map to Hechuan Hotel but only if evaluated before other conditions
- First-time group visits (e=true and f=true) default to Hechuan Hotel when all conditions are false

## Execution Checklist
1. Verify meeting starts at 09:00 (condition a is false)
2. Confirm arrival by intercity coach (condition b is false)
3. Check 3-night booking (condition c is true)
4. Since condition c is first true, select Hechuan Hotel
5. Validate no other conditions override this selection

## Cautions
- Strictly follow a → b → c evaluation order
- Coach arrivals (condition b=false) do not trigger train-specific mappings
- Ensure 3-night stays (condition c=true) are confirmed before defaulting
- First-time visit (e=true) and group size (f=true) only apply when all conditions are false

Current observations and environment feedback always override this skill.