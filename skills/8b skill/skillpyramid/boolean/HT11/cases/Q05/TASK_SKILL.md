# Hotel Selection Based on Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate hotel by evaluating conditions in a strict order (a → b → c) and applying the first true condition or default.

## Possible Strategies
1. Check if the meeting starts before 09:00 (condition a). 
2. Verify if the lead guest arrives via train (condition b). 
3. Confirm if the booking covers three consecutive nights (condition c). 
4. If all conditions are false, use the default hotel selection.

## Retrieved Lessons
- When condition `b` (train intercity arrival) is true and no earlier conditions (a/c) are true, select **Hechuan Hotel**.
- Condition `d` (arrival after 22:00) is false here (arrival at 20:40), so it does not override.
- The stay duration is one night, making condition `c` (three consecutive nights) false.

## Execution Checklist
1. **Check condition a**: The first meeting is at 14:00, which is after 09:00 → **false**.
2. **Check condition b**: The lead guest arrives via high-speed train (final intercity leg is train) → **true**.
3. **Check condition c**: The trip covers one night, not three consecutive nights → **false**.
4. **Apply condition b**: Since `b` is the first true condition, select **Hechuan Hotel**.

## Cautions
- Ensure the final intercity leg is a train for condition `b` to apply.
- Verify stay duration explicitly (one night here) to confirm condition `c` is false.
- No need to evaluate condition `d` or `e`/`f` as they are not part of the primary evaluation sequence.

Current observations and environment feedback always override this skill.