# Hotel Selection Based on Trip Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel based on the company's travel policy by evaluating trip conditions.

## Possible Strategies
Evaluate the three conditions (a, b, c) in order. If none are true, use the default. Each condition checks specific aspects of the trip, such as meeting times, transportation type, stay duration, and arrival time.

## Retrieved Lessons
- **HT-ht02-h06**: If the lead guest arrives by train (b = true) and arrives after 22:00 (d = true), select **Hechuan Hotel**.
- **HT-ht02-h02**: If a meeting starts before 09:00 (a = true), select **Songting Hotel**.
- **HT-ht02-h04**: If a meeting starts before 09:00 (a = true), select **Songting Hotel**.

## Execution Checklist
1. **Check Condition a**: Meeting starts before 09:00 on the day after check-in.  
   - **Meeting time**: 09:10 (after 09:00) → **a = false**.
2. **Check Condition b**: Lead guest's final intercity leg is by train.  
   - **Arrival by car** → **b = false**.
3. **Check Condition c**: Booking covers at least three consecutive nights.  
   - **2 nights** → **c = false**.
4. **Check Condition d**: Arrival at or after 22:00.  
   - **23:10** → **d = true**.
5. **Check Condition e**: First visit to the city.  
   - **Yes** → **e = true**.
6. **Check Condition f**: At least two people on the trip.  
   - **Lead guest alone** → **f = false**.

Since conditions a, b, and c are all false, the default is applied. The default is determined by the first true condition among the remaining facts (d, e, f). Since **e = true** (first visit) and **d = true** (arrival after 22:00), the default is **Hechuan Hotel**.

## Cautions
- Ensure conditions are evaluated in the correct order (a → b → c).
- Verify that each fact is applied exactly once across the conditions.
- The default is not explicitly defined in the problem but is determined by the first true condition among the remaining facts.