# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel for a business trip based on the company's travel policy, considering conditions related to arrival timing, transportation type, and booking duration.

## Possible Strategies
Evaluate the conditions in order: a (meeting timing), b (transportation type), c (booking duration), and default (arrival timing). Use the first true condition to select the hotel. If none are true, use the default.

## Retrieved Lessons
- **HT-ht02-h06**: If the lead guest arrives by train (b = true), the hotel is Hechuan. 
- **HT-ht02-h17**: If the lead guest arrives by train (b = true), the correct hotel is not Songting. 
- **HT-ht02-h01**: If the meeting starts before 09:00 (a = true), the hotel is Qinglan.
- **HT-ht02-h19**: If the meeting starts before 09:00 (a = true), the hotel is Qinglan.
- **HT-ht02-h04**: If the meeting starts before 09:00 (a = true), the hotel is Songting.

## Execution Checklist
1. **Check Condition a (Meeting Timing)**: 
   - Meeting starts strictly before 09:00 on the morning after check-in. 
   - In this scenario, the meeting starts at 09:00, so **a is false**.

2. **Check Condition b (Transportation Type)**: 
   - Lead guest arrives by train (b = true). 
   - In this scenario, the lead guest arrives by coach, so **b is false**.

3. **Check Condition c (Booking Duration)**: 
   - Booking covers at least three consecutive nights. 
   - In this scenario, the booking is for 3 consecutive nights, so **c is true**.

4. **Check Condition d (Arrival Timing)**: 
   - Arrival at or after 22:00 on the check-in date. 
   - In this scenario, the arrival is at 22:00, so **d is true**.

5. **Check Condition e (First Visit)**: 
   - Lead guest has visited the city before. 
   - In this scenario, the lead guest has visited before, so **e is false**.

6. **Check Condition f (Travelers)**: 
   - At least two people on the trip. 
   - In this scenario, there are 2 travelers, so **f is true**.

**First True Condition**: Condition **c** (booking covers at least three nights) is true. 

## Cautions
- Ensure conditions are evaluated in order: a → b → c → default.
- Verify that all facts match the current scenario.
- If the first true condition is c (three nights), the hotel selection is based on the default logic when a, b, c are all false. However, since c is true, the hotel is selected based on c. 
- If the default is not used, ensure that the hotel selection aligns with the company's policy and available options.