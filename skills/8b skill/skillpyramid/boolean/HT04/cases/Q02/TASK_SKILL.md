# Hotel Selection via Condition Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select a hotel based on the first true condition from a predefined sequence of criteria, with a fallback default when all primary conditions are false.

## Possible Strategies
1. **Evaluate Conditions in Order**: Check conditions a (meeting before 09:00), b (train arrival), and c (three consecutive nights) in sequence. The first true condition determines the hotel.
2. **Prioritize Condition a**: If condition a is true, prioritize it over b and c, as historical data (e.g., HT-ht04-h07) shows it directly maps to a hotel option.
3. **Rule Out Conflicting Options**: Use feedback from historical submissions to eliminate invalid hotels (e.g., Songting Hotel when a is true, per HT-ht04-h17).

## Retrieved Lessons
- **Condition a (meeting before 09:00)**: When true, Songting Hotel is invalid (HT-ht04-h17), and Hechuan Hotel was correct in a similar case (HT-ht04-h07).
- **Condition e (first visit)**: If true and a is false, Yunbo Hotel is invalid (HT-ht04-h10), but this does not apply here.
- **Condition c (three consecutive nights)**: While true, it is secondary to a and b in priority.

## Execution Checklist
1. **Check Condition a**: The meeting starts at 08:30 (before 09:00), so **a is true**.
2. **Eliminate Invalid Options**: Rule out Songting Hotel (HT-ht04-h17).
3. **Select Based on First True Condition**: Since a is true, use its associated hotel. Historical data (HT-ht04-h07) indicates **Hechuan Hotel** is valid when a is true.
4. **Verify No Conflicts**: Ensure no other conditions (e.g., d, e, f) override a. Here, a takes precedence.

## Cautions
- **Condition Mapping Uncertainty**: The exact mapping of conditions to hotels is not fully resolved, so rely on historical feedback (e.g., HT-ht04-h07).
- **Default Fallback**: If all primary conditions fail, use the default, but this scenario does not require it.
- **Dynamic Feedback**: Current observations and environment feedback always override this skill.

Current observations and environment feedback always override this skill.