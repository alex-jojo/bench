# Hotel Selection for Train Arrival

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate hotel for trips arriving via train (condition b = true) using shared condition evaluation logic with train-specific exclusions.

## Possible Strategies
1. Evaluate conditions in order: a → b → c → d → e → f.
2. If condition **b** (train arrival) is the first true condition, select Qinglan Hotel.
3. If condition **a** (meeting before 09:00) is the first true condition, use the default logic.
4. If condition **c** (three consecutive nights) is the first true condition, select Hechuan Hotel.
5. If all conditions are false, use the default option.

## Retrieved Lessons
- **HT-ht06-h17**: Selects Qinglan Hotel when condition b (train arrival) is the first true condition.
- **HT-ht06-h14**: Selects Hechuan Hotel when condition c (three consecutive nights) is the first true condition.
- **condition-evaluation-hechuan**: Uses shared condition evaluation logic to determine hotel selection based on first true condition.

## Execution Checklist
1. **Check condition a**: Meeting starts at 08:20 (before 09:00) → **true**.
2. **Check condition b**: Lead guest arrives by train → **true**.
3. **Check condition c**: Booking covers 5 consecutive nights → **true**.
4. **Check condition d**: Arrival at 23:10 (after 22:00) → **true**.
5. **Check condition e**: Lead guest has visited before → **false**.
6. **Check condition f**: Only one person on the trip → **false**.

- **First true condition**: Condition **a** is true first.
- **Conflict Resolution**: Despite condition a being true, condition **b** (train arrival) takes precedence in train-specific logic.
- **Final Decision**: Select **Qinglan Hotel** based on train arrival (condition b = true).

## Cautions
- Assumes condition b (train arrival) overrides condition a in train-specific logic.
- Prioritizes train arrival (b) over meeting time (a) when both are true.
- Ensures consistency with shared condition evaluation logic while excluding "Yunbo Hotel" for train arrivals.
- Default option is only used if all conditions (a, b, c) are false.

Current observations and environment feedback always override this skill.