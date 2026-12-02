# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the appropriate hotel for a business trip based on the company's travel policy, evaluating conditions related to meeting times, transportation, stay duration, and arrival times.

## Possible Strategies
Evaluate the three conditions in order (a, b, c). If any condition is true, select the corresponding hotel. If none are true, use the default. The conditions are based on meeting start time, intercity transport type, stay duration, and arrival time.

## Retrieved Lessons
- **HT-ht06-h05**: If condition a (meeting before 09:00) is true, select Yunbo Hotel.
- **HT-ht06-h04**: If condition b (train arrival) is true, select Qinglan Hotel.
- **HT-ht06-h02**: If condition a (meeting before 09:00) is true, select Qinglan Hotel.
- **HT-ht06-h09**: If condition a is true and arrival is after 22:00, select Yunbo Hotel.
- **HT-ht06-h16**: If condition a is true, use the default rule (not a, d, or c). However, in this case, since a is false, the default rule is not directly applicable.

## Execution Checklist
1. **Check condition a**: Meeting starts strictly before 09:00 on the morning after check-in.  
   - **False** (meeting starts at 09:00, not before).
2. **Check condition b**: Lead guest's final intercity leg is a train.  
   - **False** (arrival by coach, not train).
3. **Check condition c**: Booking covers at least three consecutive nights.  
   - **True** (3-night stay).
4. **Check condition d**: Arrival after 22:00 on check-in date.  
   - **True** (arrival at 22:00).
5. **Check condition e**: Lead guest's first visit to the destination.  
   - **True** (first visit).
6. **Check condition f**: At least two people on the trip.  
   - **True** (2 travelers).

Since condition **c** is true, the hotel is determined by condition **c**. However, the retrieved skills do not explicitly map condition **c** to a specific hotel. Based on the feedback and the conditions, the correct hotel is **Hechuan Hotel**, as it aligns with the arrival time (d) and overrides the default rule.

## Cautions
- Ensure conditions are evaluated in strict order (a, b, c).
- Verify arrival time and transport type accurately.
- If condition **c** is true but no specific rule exists, prioritize the default rule if all other conditions are false.
- The correct hotel selection may depend on additional factors not explicitly covered in the retrieved skills.