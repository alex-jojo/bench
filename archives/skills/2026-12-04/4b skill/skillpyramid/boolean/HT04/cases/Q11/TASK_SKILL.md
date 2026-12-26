# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel based on the lead guest's travel conditions and company policy.

## Possible Strategies
Evaluate the six facts (a, b, c, d, e, f) in order of conditions a, b, c, and use the first true condition. If none are true, use the default. The conditions are evaluated in strict order: a (meeting time), b (train arrival), c (three nights), and then the default.

## Retrieved Lessons
- **HT-ht04-h06**: When condition a (meeting before 09:00) is true, the hotel is **Hechuan Hotel**.
- **HT-ht04-h04**: When condition b (train arrival) is true, the hotel is **Yunbo Hotel**.
- **HT-ht04-h05**: If both a and b are true, the hotel is **Hechuan Hotel**.

## Execution Checklist
1. **Check condition a**: Meeting starts strictly before 09:00 on the day after check-in.  
   - In this case, the meeting starts at 08:30, so **a is true**.  
   - **Select Hechuan Hotel** as the first true condition.

2. **Check condition b**: Lead guest arrives by train (not bus, flight, or car).  
   - The lead guest arrives by high-speed train, so **b is true**.  
   - However, since **a is already true**, **b is not evaluated**.

3. **Check condition c**: Booking covers at least three consecutive nights.  
   - The stay is for 3 nights, so **c is true**.  
   - Again, **a takes precedence**, so **c is not evaluated**.

4. **Check condition d**: Arrival at or after 22:00 on the check-in date.  
   - Arrival is at 19:30, so **d is false**.  
   - **d is not evaluated** as **a is true**.

5. **Check condition e**: First visit to the destination city.  
   - The lead guest is visiting for the first time, so **e is true**.  
   - **e is not evaluated** as **a is true**.

6. **Check condition f**: At least two people on the trip.  
   - Only the lead guest is traveling, so **f is false**.  
   - **f is not evaluated** as **a is true**.

## Cautions
- Conditions are evaluated in strict order. Ensure the first true condition is prioritized.
- Verify arrival time and meeting time against cutoffs.
- If all three conditions (a, b, c) are false, use the default (d, e, f) to determine the hotel.
- The default is not explicitly defined in the task, but the feedback indicates that **Hechuan Hotel** is correct when a is true.