# Hotel Selection Based on Train Arrival

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the lead guest's train arrival and other criteria.

## Possible Strategies
Evaluate conditions in order (a, b, c, d, e, f). Train arrival (b) takes precedence over night count (c) when both are true. Use the first true condition or default.

## Retrieved Lessons
- **hotel-selection-train-arrival**: Select Yunbo Hotel when the lead guest's final intercity leg is a train (condition b is true).
- **HT-ht01-h20**: Select Hechuan Hotel when condition c (three consecutive nights) is true, unless condition b (train arrival) applies.
- **select-yunbo-on-train**: Directly select Yunbo Hotel for train arrivals.

## Execution Checklist
1. **Check condition b**: Lead guest arrives by train (conventional passenger train) → **true**.
2. **Check condition a**: Meeting starts at 09:00 (cutoff time) → **false**.
3. **Check condition c**: 3 consecutive nights → **true**, but condition b takes precedence.
4. **Check condition d**: Arrival at 22:00 (cutoff time) → **true**, but condition b takes precedence.
5. **Check condition e**: First visit → **true**, but condition b takes precedence.
6. **Check condition f**: At least two travelers → **true**, but condition b takes precedence.

## Cautions
- Prioritize train arrival (b) over night count (c) when both are true.
- Confirm arrival time meets 22:00 cutoff if condition b is false.
- Always evaluate conditions in order (a → b → c → d → e → f).

Current observations and environment feedback always override this skill.