# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel for a business trip based on the company's travel policy, considering meeting times, transportation methods, and stay duration.

## Possible Strategies
1. Evaluate the three conditions in order: a (meeting time), b (transportation method), and c (stay duration). The first true condition determines the hotel.
2. If none of the conditions are met, use the default hotel option.

## Retrieved Lessons
- **Condition a (meeting time)**: If the meeting starts strictly before 09:00 on the morning after check-in, the hotel is determined by this condition. For example, a meeting at 08:30 satisfies this condition.
- **Condition b (transportation method)**: If the lead guest arrives by train, the hotel is determined by this condition. However, this is only relevant if the first true condition is not met.
- **Condition c (stay duration)**: If the booking covers at least three consecutive nights, the hotel is determined by this condition. In this case, the stay is for one night, so this condition is false.
- **Default**: If none of the conditions are met, the default hotel is used.

## Execution Checklist
1. **Check Condition a**: 
   - Meeting starts before 09:00 on the morning after check-in. 
   - If true, the hotel is determined by condition a. 
   - Example: Meeting at 08:30 satisfies this condition.
2. **Check Condition b**: 
   - Lead guest arrives by train (not coach, flight, or car). 
   - If true and condition a is false, the hotel is determined by this condition.
3. **Check Condition c**: 
   - Booking covers at least three consecutive nights. 
   - If true and conditions a and b are false, the hotel is determined by this condition.
4. **Use Default**: 
   - If none of the conditions are met, select the default hotel.

## Cautions
- Ensure the meeting time is strictly before 09:00 on the morning after check-in.
- Verify the transportation method (train, bus, flight, or car) to determine if condition b applies.
- Confirm the stay duration meets the three-night requirement for condition c.
- The default hotel is used only if none of the conditions are met.
- Current observations and environment feedback always override this skill.