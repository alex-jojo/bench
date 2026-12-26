# Hotel Selection Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the company's travel policy by evaluating conditions in order (a → b → c) and applying the first true condition.

## Possible Strategies
1. Check if the meeting starts before 09:00 (condition a) - **True** (08:59)
2. Verify train arrival (condition b) - **True** (conventional passenger train)
3. Confirm three consecutive nights (condition c) - **True** (3 nights)
4. If all conditions fail, use default logic

## Retrieved Lessons
- **Condition a takes precedence**: When a meeting starts before 09:00, Yunbo Hotel is selected (ht-ht09-h17).
- **Train arrival + consecutive nights**: If both conditions b and c are true, Yunbo Hotel is selected (ht-ht09-h12).
- **Arrival timing**: If arrival is after 22:00 (condition d), Songting Hotel is selected (ht-ht09-h05).

## Execution Checklist
1. **Check condition a**: Meeting starts at 08:59 → **True**. Select **Yunbo Hotel**.
2. **Verify condition b**: Train arrival → **True**. However, condition a already triggered selection.
3. **Confirm condition c**: 3 consecutive nights → **True**. Still, condition a takes priority.
4. **Default logic**: Not needed since condition a is true.

## Cautions
- Conditions must be evaluated in strict order (a → b → c).
- Arrival time comparisons require precise cutoff analysis (22:00 threshold).
- Single occupancy scenarios (only lead guest) do not require special handling here.

Current observations and environment feedback always override this skill.