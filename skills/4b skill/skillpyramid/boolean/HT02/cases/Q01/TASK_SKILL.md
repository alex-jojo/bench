# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel based on the company's travel policy by evaluating specific conditions in order.

## Possible Strategies
Evaluate the conditions a, b, c, d, e, f in sequence. The first true condition determines the hotel. If none are true, use the default. Conditions are checked in the order: a (meeting time), b (transport type), c (stay duration), d (arrival time), e (first visit), f (travelers count).

## Retrieved Lessons
- **HT-ht02-h01**: When condition **a** (meeting starts at 08:59) is true, the hotel is **Qinglan Hotel**.
- **HT-ht02-h06**: When condition **b** (train) and **d** (arrival after 22:00) are true, the hotel is **Hechuan Hotel**.
- **HT-ht02-h04**: When condition **a** (meeting at 08:30) is true, the hotel is **Songting Hotel**.
- **HT-ht02-h02**: When condition **a** (meeting before 09:00) is true, the hotel is **Songting Hotel**.

## Execution Checklist
1. **Check condition a**: If the meeting starts strictly before 09:00 on the day after check-in, select **Songting Hotel**.
2. **Check condition b**: If the lead guest's final intercity leg is a train (not bus, flight, or car), and arrival is after 22:00, select **Hechuan Hotel**.
3. **Check condition c**: If the booking covers at least three consecutive nights, use this condition if a and b are false.
4. **Check condition d**: If arrival is at or after 22:00, use this condition if a, b, and c are false.
5. **Check condition e**: If this is the lead guest's first visit, use this condition if a, b, c, and d are false.
6. **Check condition f**: If at least two people are on the trip, use this condition if all other conditions are false.

## Cautions
- Ensure conditions are evaluated in strict order. Prioritize the first true condition.
- Verify all facts are applied correctly. If the first true condition is a, select the corresponding hotel.
- If the first true condition is b and d, select Hechuan Hotel. If the first true condition is a, select Songting Hotel.
- Current observations and environment feedback always override this skill.