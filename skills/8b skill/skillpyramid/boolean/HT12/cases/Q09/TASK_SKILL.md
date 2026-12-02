# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on company travel policies, evaluating conditions a, b, c in order and using the default when all are false.

## Possible Strategies
Evaluate conditions a (meeting before 09:00), b (train intercity leg), and c (three consecutive nights) in order. If none are met, use the default selection. Map conditions to hotel options using priority enforcement.

## Retrieved Lessons
- When condition a is true, Songting Hotel is selected.
- When condition b is true, Songting Hotel is selected.
- When condition c is true, Songting Hotel is selected.
- When e (first visit), c (three nights), and d (arrival after 22:00) are true, Qinglan Hotel is excluded.
- Default selection applies when a, b, and c are false.

## Execution Checklist
1. **Check condition a**: Meeting starts strictly before 09:00 on the morning after check-in.  
   - The meeting is at 14:00, so **a = false**.
2. **Check condition b**: Lead guest's intercity leg is a train.  
   - The lead guest arrived via flight, so **b = false**.
3. **Check condition c**: Booking covers at least three consecutive nights.  
   - The trip covers one night, so **c = false**.
4. **Default selection**: All conditions are false.  
   - The default is the fourth option, which is **Qinglan Hotel** (as other conditions do not exclude it).

## Cautions
- Ensure conditions are evaluated in order (a → b → c).
- The default selection may vary based on unlisted factors, but Qinglan Hotel is the fallback when no conditions apply.
- The lead guest's previous visit (e = false) and single-night stay (c = false) confirm the default applies.
Current observations and environment feedback always override this skill.