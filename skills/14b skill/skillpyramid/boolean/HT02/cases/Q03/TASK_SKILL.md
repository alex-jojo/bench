# Hotel Selection Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Business trip hotel selection based on structured conditions (a-f) and their prioritization.

## Possible Strategies
Evaluate conditions sequentially: 
1. Check if a meeting starts strictly before 09:00 on the day after check-in (Condition a). If true, select Qinglan Hotel.
2. If a is false, check if the lead guest arrived by train (Condition b) and after 22:00 (Condition d). If true, select Hechuan Hotel.
3. If neither a nor b/d apply, check if this is the lead guest's first visit (Condition e) and ≥3 nights (Condition c). If true, use the default hotel (Yunbo Hotel).

## Retrieved Lessons
- **HT-ht02-h05**: When Condition a (early meeting) is true, select Qinglan Hotel. This applies to meetings strictly before 09:00.
- **HT-ht02-h10**: When Condition b (train arrival) is true, select Hechuan Hotel. This takes precedence over other conditions if evaluated first.
- **HT-ht02-h12**: When Conditions a, d, and e are true, avoid Songting Hotel. This implies Songting is not the correct choice for early meetings, late arrivals, and first-time visits.

## Execution Checklist
1. **Check Condition a**: Is the first meeting after check-in strictly before 09:00? 
   - In this case: Meeting starts at 09:10 → **False**.
2. **Check Condition b and d**: Did the lead guest arrive by train (b = true) and after 22:00 (d = true)?
   - Train arrival (b = true) and arrival at 23:10 (d = true) → **True**. Select **Hechuan Hotel**.
3. **If no conditions apply**: Default to **Yunbo Hotel** (not explicitly tested here but implied by fallback logic).

## Cautions
- Conditions must be evaluated in strict order (a → b/d → e/c).
- Default hotel (Yunbo) is only used when all conditions are false.
- Arrival time comparisons require local time zone awareness (23:10 is valid for d).
- If Condition b is false (e.g., flight/car), check Condition d (arrival after 22:00) next.

Current observations and environment feedback always override this skill.