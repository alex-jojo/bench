# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy by evaluating the conditions a, b, c, and the default.

## Possible Strategies
1. **Evaluate Condition a**: Check if the meeting starts before 09:00 on the morning after check-in. If true, use the corresponding hotel.
2. **Evaluate Condition b**: Check if the lead guest's final intercity leg is by train. If true, use the corresponding hotel.
3. **Evaluate Condition c**: Check if the booking covers at least three consecutive nights. If true, use the corresponding hotel.
4. **Use Default**: If all three conditions (a, b, c) are false, use the default hotel selection based on condition d (arrival time).

## Retrieved Lessons
- **HT-ht06-h08**: When all conditions (a, b, c) are false, the default is Hechuan Hotel.
- **HT-ht06-h13**: When the lead guest arrives by train (b = true), the hotel is Yunbo Hotel.
- **HT-ht06-h04**: When the lead guest arrives by train (b = true), the hotel is Yunbo Hotel.
- **HT-ht06-h16**: When the arrival is after 22:00 (d = true), the default is Hechuan Hotel.

## Execution Checklist
- **Check Condition a**: Meeting starts before 09:00 on the morning after check-in. **False** (meeting starts at 09:10).
- **Check Condition b**: Final intercity leg is by train. **False** (arrived by car).
- **Check Condition c**: Booking covers at least three consecutive nights. **False** (2 nights).
- **Check Condition d**: Arrival at or after 22:00 on the check-in date. **True** (23:10).
- **Use Default**: Since all three conditions (a, b, c) are false, use the default based on condition d. **Hechuan Hotel** is the correct choice.

## Cautions
- Ensure conditions are evaluated in the correct order (a, b, c).
- If the default is used, verify that condition d (arrival time) is met.
- The default may vary based on specific scenarios, so always cross-check with the problem's structure and feedback.