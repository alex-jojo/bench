# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel for a business trip based on the company's travel policy, considering conditions related to arrival time, meeting schedule, and guest details.

## Possible Strategies
1. **Evaluate Conditions in Order**: Check the conditions a, b, c, d, e, f in sequence. The first true condition determines the hotel.
2. **Use Default if No Conditions Apply**: If none of the conditions are true, use the default hotel.

## Retrieved Lessons
- **Condition a**: If the meeting starts before 09:00 on the day after check-in, the hotel is determined by this condition. However, in cases where this condition is true, the hotel may not be Songting as per feedback.
- **Condition c**: If the booking covers at least three consecutive nights, this condition may influence the hotel selection.
- **Condition e**: If it's the lead guest's first visit, this condition may also influence the hotel selection.

## Execution Checklist
1. **Check Condition a**: Meeting starts before 09:00 on the day after check-in.
   - If true, evaluate the hotel based on this condition.
   - If false, proceed to the next condition.
2. **Check Condition b**: Lead guest's final intercity leg is a train.
   - If true, use this condition to determine the hotel.
   - If false, proceed to the next condition.
3. **Check Condition c**: Booking covers at least three consecutive nights.
   - If true, use this condition to determine the hotel.
   - If false, proceed to the next condition.
4. **Check Condition d**: Hotel arrival time is at or after 22:00 on the check-in date.
   - If true, use this condition to determine the hotel.
   - If false, proceed to the next condition.
5. **Check Condition e**: Lead guest's first visit to the destination city.
   - If true, use this condition to determine the hotel.
   - If false, proceed to the next condition.
6. **Check Condition f**: At least two people on the trip.
   - If true, use this condition to determine the hotel.
   - If false, use the default hotel.

## Cautions
- Ensure that the conditions are evaluated in the correct order.
- If the feedback indicates that a previously assumed hotel is incorrect, re-evaluate the conditions and consider alternative mappings.
- The default hotel should be used only when none of the conditions are true.
Current observations and environment feedback always override this skill.