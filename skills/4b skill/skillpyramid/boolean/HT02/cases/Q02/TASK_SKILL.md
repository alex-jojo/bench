# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the contract hotel based on the company's travel policy by evaluating conditions related to the itinerary.

## Possible Strategies
Evaluate conditions a (meeting before 09:00), b (train arrival), and c (three consecutive nights) in order. If any condition is true, select the corresponding hotel. If none are true, use the default.

## Retrieved Lessons
- **HT-ht02-h01**: Select Songting Hotel when condition a (meeting before 09:00) is true.
- **HT-ht02-h14**: Select Hechuan Hotel when condition b (train arrival) is true.
- **HT-ht02-h18**: Select Hechuan Hotel when condition c (three consecutive nights) is true.

## Execution Checklist
1. **Check condition a**: Is the meeting strictly before 09:00 on the morning after check-in?  
   - In this case, the meeting starts at 09:00, so condition a is **false**.
2. **Check condition b**: Is the lead guest arriving by train?  
   - The lead guest is arriving by intercity coach, so condition b is **false**.
3. **Check condition c**: Does the booking cover at least three consecutive nights?  
   - The booking is for 3 consecutive nights, so condition c is **true**.
4. **Check condition d**: Is the hotel arrival at or after 22:00 on the check-in date?  
   - The arrival is expected at 22:00, so condition d is **true**. However, condition d is not part of the three conditions (a, b, c) and does not override them.
5. **Check condition e**: Is this the lead guest's first visit to the destination?  
   - Yes, so condition e is **true**.
6. **Check condition f**: Are there at least two people on the trip?  
   - Yes, so condition f is **true**.

## Cautions
- Conditions are evaluated in the order a → b → c. If any condition is true, the corresponding hotel is selected.
- Condition d (arrival time) is not part of the three conditions but may influence the selection if it meets the criteria (e.g., arrival at 22:00 or later).
- If condition c is true, Hechuan Hotel is selected, as confirmed by HT-ht02-h18.
- Ensure all facts are applied as per the task structure and that conditions are evaluated in the correct order.

Current observations and environment feedback always override this skill.