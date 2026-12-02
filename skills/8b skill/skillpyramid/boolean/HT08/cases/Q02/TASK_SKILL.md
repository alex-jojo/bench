# Hotel Selector by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the company's travel policy by evaluating conditions a (meeting before 09:00), b (train arrival), and c (three consecutive nights) in order, with a default option if all conditions are false.

## Possible Strategies
1. **Evaluate conditions in order**: Check if condition `a` (meeting before 09:00) is true first. If true, select the hotel associated with `a`.
2. **Condition `a` prioritization**: If the first meeting is at 08:45 (before 09:00), prioritize hotels aligned with early morning meetings.
3. **Condition `b` exclusion**: Since the lead guest arrives via flight (not train), condition `b` is false and skipped.
4. **Condition `c` validation**: The trip spans 4 consecutive nights, making condition `c` true, but since `a` is already true, it is not evaluated further.

## Retrieved Lessons
- **Condition `a` logic**: When a meeting starts before 09:00 (e.g., 08:45), hotels like Songting are prioritized.
- **Default fallback**: If all conditions are false, the default hotel (Hechuan) is used, but this scenario does not apply here.
- **Arrival time impact**: Arrival at 00:20 on the day after check-in (after 22:00 cutoff) affects availability but does not override condition `a`.

## Execution Checklist
- **Check condition `a`**: Confirm the first meeting is at 08:45 (before 09:00). ✅ True
- **Verify arrival method**: Confirm the lead guest arrives via flight (not train). ✅ True (b = false)
- **Confirm trip duration**: Ensure the trip spans 4 consecutive nights. ✅ True (c = true, but `a` is evaluated first)
- **Select hotel for condition `a`**: Choose Songting Hotel based on prioritization for early morning meetings.

## Cautions
- **Avoid overriding condition `a`**: Even though the trip has 4 nights (c = true), condition `a` is evaluated first and takes precedence.
- **Flight arrival handling**: Since condition `b` is false, ensure no train-specific logic is applied.
- **Default hotel**: Only use Hechuan if all conditions (a, b, c) are false, which is not the case here.

Current observations and environment feedback always override this skill.