# Hotel Selection Policy Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on business trip conditions, prioritizing the first true condition (a, b, c) in order. If none apply, use the default option.

## Possible Strategies
1. **Evaluate Condition a**: Check if the meeting starts before 09:00 on the day after check-in. If true, select Hechuan Hotel.
2. **Evaluate Condition b**: Check if the lead guest arrives by train. If true, select Yunbo Hotel.
3. **Evaluate Condition c**: Check if the booking covers at least three consecutive nights. If true, select Songting Hotel.
4. **Evaluate Condition d**: Check if the arrival is at or after 22:00 on the check-in date. If true, select Qinglan Hotel.
5. **Default**: If none of the above conditions are true, select Qinglan Hotel.

## Retrieved Lessons
- **hotel-selection-condition-priority**: Prioritize condition a (meeting time) over condition b (train arrival) when both are true.
- **HT-ht08-h19**: Select Hechuan Hotel if condition a is true and this is the lead guest's first visit. However, this case is not applicable since the lead guest has visited before.
- **HT-ht08-h20**: Prioritize condition d (arrival timing) when applicable, but condition a is evaluated first.

## Execution Checklist
1. **Check Condition a**: The lead guest's first meeting starts at 08:20 on the day after check-in (before 09:00). **True**.
2. **Check Condition b**: The lead guest arrives by train. **True**.
3. **Check Condition c**: The trip covers 5 consecutive nights (≥3 nights). **True**.
4. **Check Condition d**: The lead guest arrives at 23:10 (after 22:00). **True**.
5. **Apply Priority**: Since condition a is true, select Hechuan Hotel based on the first true condition.

## Cautions
- Ensure all conditions are evaluated in strict order (a → b → c → d).
- Verify that condition a takes precedence over condition b when both are true.
- If the lead guest is not a first-time visitor (e is false), HT-ht08-h19 is not applicable.
- Confirm that the default (Qinglan Hotel) is used only when all conditions fail.