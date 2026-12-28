# Hotel Selection Policy Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the lead guest's business trip conditions, prioritizing the first true condition (a, b, c, d) in order. If none apply, use the default.

## Possible Strategies
1. Evaluate conditions a (meeting time), b (train arrival), c (three nights), and d (arrival time) in sequence.
2. If condition a is true (meeting before 09:00), select Hechuan Hotel.
3. If condition b is true (train arrival), select Yunbo Hotel.
4. If condition c is true (three consecutive nights), select Songting Hotel.
5. If condition d is true (arrival after 22:00), select Qinglan Hotel.
6. If none of the above, use the default (Qinglan Hotel).

## Retrieved Lessons
- **hotel-selection-condition-priority**: Prioritize condition a over b. If a is true, select Hechuan Hotel.
- **HT-ht08-h19**: Hechuan Hotel is selected when a is true and this is the first visit. However, since the lead guest has visited before (e is false), this lesson does not apply.
- **HT-ht08-h20**: Prioritize condition d (arrival after 22:00) when applicable. In this case, arrival is at 23:10, so d is true.

## Execution Checklist
- **Check condition a**: Meeting starts at 08:20 (before 09:00) → **true**.
- **Check condition b**: Arrived by train → **true**.
- **Check condition c**: 5 consecutive nights → **true** (since 5 ≥ 3).
- **Check condition d**: Arrival at 23:10 (after 22:00) → **true**.
- **Check condition e**: Not first visit → **false**.
- **Check condition f**: Only one person → **false**.

**Decision**: Evaluate conditions in order. Condition a is true, so Hechuan Hotel is selected. However, condition d is also true, but since a is checked first, it takes precedence.

## Cautions
- Ensure conditions are evaluated in strict order (a → b → c → d).
- Verify arrival time and meeting time against cutoffs.
- Confirm group size and first visit status.
- If multiple conditions are true, prioritize the first one in the sequence.