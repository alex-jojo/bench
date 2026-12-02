# Hotel Selection Based on Train Arrival and Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the contract hotel based on the lead guest's travel method, arrival time, and trip details, prioritizing conditions that trigger specific hotel selections.

## Possible Strategies
1. **Condition a (Meeting before 09:00):** If true, select Hechuan Hotel.
2. **Condition b (Train arrival):** If true, evaluate with the hotel-selection-based-on-condition-priority skill.
3. **Condition c (Three nights):** If true, select Hechuan Hotel unless overridden by train-arrival-late-check-in.
4. **Condition d (Late check-in):** If true, select Yunbo Hotel if train arrival.
5. **Condition e (First visit):** If true, consider Hechuan Hotel.
6. **Condition f (At least two people):** If true, consider Hechuan Hotel.

## Retrieved Lessons
- **HT-ht11-h07:** When train arrival (b) and late check-in (d) are true, select Yunbo Hotel.
- **HT-ht11-h15:** If meeting is before 09:00 (a), select Hechuan Hotel.
- **HT-ht11-h10:** If three nights (c) are true, select Hechuan Hotel unless overridden by train-arrival-late-check-in.

## Execution Checklist
1. **Check condition a:** Meeting starts before 09:00? (False in this case)
2. **Check condition b:** Train arrival? (True)
3. **Check condition c:** Three consecutive nights? (False)
4. **Check condition d:** Arrival after 22:00? (False)
5. **Check condition e:** First visit? (True)
6. **Check condition f:** At least two people? (True)

## Cautions
- Conditions are evaluated in strict order (a → b → c → d → e → f).
- Ambiguities in condition overlaps require default fallback.
- Train-arrival-late-check-in logic only applies if both b and d are true.