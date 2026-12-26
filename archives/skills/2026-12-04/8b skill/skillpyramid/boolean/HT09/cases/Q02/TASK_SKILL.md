# Hotel Selection Based on Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel by evaluating conditions a (meeting time), b (train arrival), and c (consecutive nights) in order, with a fallback to default logic if none apply.

## Possible Strategies
1. Check if the first meeting is before 09:00 (condition a). If true, select Yunbo Hotel.
2. If condition a is false, check if the lead guest arrived by train (condition b). If true, apply train-specific hotel selection.
3. If condition b is false, check for three consecutive nights (condition c). If true, prioritize extended stay options.
4. If all conditions fail, use the default hotel based on first-time visitor needs.

## Retrieved Lessons
- **Condition a priority**: When a meeting starts before 09:00 post-check-in (e.g., 08:20), Yunbo Hotel is selected (ht-ht09-h17).
- **Train arrival override**: If the lead guest arrives by train (condition b) and meets other criteria, Yunbo Hotel may still be selected (ht-ht09-h12).
- **First-time visitor fallback**: For late arrivals (after 22:00) with single occupancy, Songting or Hechuan Hotels are preferred (ht-ht09-h04).

## Execution Checklist
- **Check condition a**: The first meeting is at 08:20, which is strictly before 09:00 → **Condition a is true**.
- **Apply condition a logic**: Select Yunbo Hotel as per ht-ht09-h17.
- **Verify no conflicting conditions**: 
  - Condition b (train arrival) is true but secondary to condition a.
  - Condition c (5 consecutive nights) is true but not evaluated due to condition a priority.
  - Fact e (first visit) is false, so no override applies.
- **Default logic**: Not needed since condition a is true.

## Cautions
- Condition a takes precedence over all other conditions.
- Ensure arrival time (23:10) and first-time visit status (false) do not trigger unrelated fallbacks.
- Avoid selecting Qinglan Hotel unless condition b is the only true condition.

Current observations and environment feedback always override this skill.