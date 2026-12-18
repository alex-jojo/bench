# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy by evaluating conditions a-f in order and applying the first true condition's mapped hotel. If all conditions are false, use the default option.

## Possible Strategies
1. **Evaluate Conditions in Order**: Check conditions a (meeting time), b (intercity leg), c (stay duration), d (arrival time), e (first visit), and f (number of travelers) sequentially.
2. **Map Conditions to Hotels**: Use the first true condition to determine the hotel. If all conditions are false, default to the fourth option.
3. **Resolve Conflicts**: Prioritize earlier conditions in the evaluation order. For conflicting mappings (e.g., b = true), use the most recent or relevant skill.

## Retrieved Lessons
- **Condition b (Train Travel)**: When the lead guest's final intercity leg is a train (high-speed or conventional), select **Hechuan Hotel** (HT-ht07-h14). This is supported by trajectory H14, where the high-speed train route triggered condition b, and the correct label was confirmed.
- **Condition b (Train Travel)**: In some cases, **Songting Hotel** is associated with condition b (HT-ht07-h06), but this conflicts with other evidence. Prioritize the most recent and relevant skill (HT-ht07-h14).
- **Condition d (Late Arrival)**: If arrival is at or after 22:00 on the check-in date, condition d is true. However, it is overridden by earlier true conditions (e.g., b).

## Execution Checklist
1. **Check Condition a**: Is the first meeting strictly before 09:00 on the day after check-in? (No, meeting is at 14:00)
2. **Check Condition b**: Is the lead guest's final intercity leg a train? (Yes, high-speed train)
3. **Check Condition c**: Does the booking cover three consecutive nights? (No, one night)
4. **Check Condition d**: Is arrival at or after 22:00 on the check-in date? (Yes, arrival at 00:20 on the day after check-in)
5. **Check Condition e**: Is this the lead guest's first visit? (No, has visited before)
6. **Check Condition f**: Are there at least two people on the trip? (No, only the lead guest)
7. **Select Hotel**: The first true condition is **b**, which maps to **Hechuan Hotel** based on HT-ht07-h14.

## Cautions
- **Conflicting Mappings**: Condition b may map to different hotels (e.g., Songting Hotel or Hechuan Hotel) based on historical data. Prioritize the most recent or relevant skill (HT-ht07-h14).
- **Late Arrival (d)**: Even if condition d is true, it is overridden by earlier true conditions (e.g., b).
- **Single Traveler (f)**: If only one person is traveling, condition f is false and does not influence the selection.

Current observations and environment feedback always override this skill.