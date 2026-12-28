# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the company's travel policy by evaluating conditions related to the trip itinerary, including arrival time, mode of transport, meeting time, and group size.

## Possible Strategies
1. **Evaluate Condition a**: Check if the meeting starts strictly before 09:00 on the morning after check-in. If true, select Songting Hotel.
2. **Evaluate Condition b**: Check if the final intercity leg is a train (not flight, bus, or car). If true, select Hechuan Hotel.
3. **Evaluate Condition c**: Check if the booking covers at least three consecutive nights. If true, select Hechuan Hotel.
4. **Default**: If none of the above conditions are met, use the default (Hechuan Hotel for first-time visits with single travelers arriving late).

## Retrieved Lessons
- **HT-ht11-h13**: Uses condition a (meeting before 09:00) to select Songting Hotel or conditions c/b for Hechuan.
- **HT-ht11-h20**: Selects Hechuan Hotel if the lead guest arrives by train.
- **HT-ht11-h15**: Selects Hechuan Hotel if the meeting starts at 08:59 (condition a).

## Execution Checklist
- **Check Condition a**: Meeting starts before 09:00? If true, select Songting Hotel.
- **Check Condition b**: Final intercity leg is a train? If true, select Hechuan Hotel.
- **Check Condition c**: Booking covers at least three nights? If true, select Hechuan Hotel.
- **Default**: If all conditions are false, select Hechuan Hotel (first-time visit with single traveler arriving late).

## Cautions
- Ensure all conditions are evaluated in order. If the default is used, it must be based on the remaining facts (d, e, f) not covered by the three conditions.
- The default is Hechuan Hotel for first-time visits with single travelers arriving late.
Current observations and environment feedback always override this skill.