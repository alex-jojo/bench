# Hotel Selector Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel based on the company's travel policy by evaluating specific conditions related to the trip itinerary.

## Possible Strategies
Evaluate the conditions in order: first check if a meeting starts before 09:00 on the morning after check-in (condition a), then check if the lead guest's final intercity leg is by train (condition b), then check if the booking covers at least three nights (condition c). If none are true, use the default.

## Retrieved Lessons
- **HechuanHotelSelector**: Selects Hechuan Hotel when condition d (arrival after 22:00) overrides condition a (meeting before 09:00).
- **HotelSelectionWithConditionHierarchy**: Prioritizes specific overrides (e.g., d overrides a) while maintaining strict condition evaluation order.
- **HotelSelectionWithConditionPriority**: Uses condition evaluation order and override rules to determine the hotel.

## Execution Checklist
1. **Check Condition a**: A meeting starts strictly before 09:00 on the morning after the scheduled check-in date. If true, select the hotel based on this condition.
2. **Check Condition b**: The lead guest's final intercity leg is by train. If true, select the hotel based on this condition.
3. **Check Condition c**: The booking covers at least three consecutive nights. If true, select the hotel based on this condition.
4. **Default**: If none of the above conditions are true, use the default hotel selection.

## Cautions
- Ensure the conditions are evaluated in the correct order (a, b, c).
- If condition d (arrival after 22:00) overrides condition a, use Hechuan Hotel.
- Verify that the stay duration meets the required nights for condition c.
- Current observations and environment feedback always override this skill.