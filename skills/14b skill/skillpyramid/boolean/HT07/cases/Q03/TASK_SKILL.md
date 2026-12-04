# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel for a business trip based on company policy conditions and trip facts, with fallback to Qinglan Hotel when primary conditions are unmet.

## Possible Strategies
Evaluate conditions a (early meeting), b (train arrival), and c (three-night stay) in order. If all are false, use the default Qinglan Hotel fallback as documented in retrieved skills.

## Retrieved Lessons
- HT-ht07-h05: Songting Hotel is selected when condition a is true; Qinglan is fallback when a, b, c are all false
- HT-ht07-h16: Qinglan Hotel is selected when condition c is true
- HT-ht07-h10: Default Qinglan Hotel is used when a, b, c are all false, even with other conditions like d (late arrival)

## Execution Checklist
1. Evaluate condition a: Check if first meeting starts strictly before 09:00 on the morning after check-in
   - False in this case (meeting at 09:10)
2. Evaluate condition b: Check if lead guest's final intercity leg is a train
   - False (arrived by car)
3. Evaluate condition c: Check if booking covers at least three consecutive nights
   - False (only 2 nights)
4. Since all three conditions are false, apply default selection:
   - Use Qinglan Hotel as fallback per retrieved skill patterns

## Cautions
- Strictly follow the condition evaluation order (a → b → c)
- Correctly interpret time cutoffs (e.g., 22:00 for condition d)
- Default selection to Qinglan Hotel is explicitly documented in multiple retrieved skills
- Do not override default fallback unless higher-priority conditions are explicitly true

Current observations and environment feedback always override this skill.