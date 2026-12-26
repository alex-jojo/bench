# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel for a business trip based on the lead guest's travel details, meeting times, and stay duration.

## Possible Strategies
Evaluate the three conditions (a, b, c) in order. If any condition is true, select the corresponding hotel. If none are true, use the default. 

## Retrieved Lessons
- **Condition a (meeting before 09:00)**: When true, the hotel is typically "Songting Hotel" (HT-ht01-h07). However, the example shows that "Hechuan Hotel" was incorrectly selected when a was true, indicating "Songting" is the correct choice.
- **Condition c (three consecutive nights)**: When true, the hotel is "Hechuan Hotel" (HT-ht01-h20). However, this only applies if a, b, or d are false.
- **Default**: When all conditions are false, "Qinglan Hotel" is selected (HT-ht01-h12).

## Execution Checklist
1. **Check condition a**: Meeting starts strictly before 09:00 on the day after check-in.  
   - In this case, the meeting starts at 08:59 → **a is true**.  
   - **Action**: Use "Songting Hotel" as the selected hotel.  

2. **Check condition b**: Final intercity leg is a train.  
   - Arrival is by coach → **b is false**.  

3. **Check condition c**: Booking covers at least three consecutive nights.  
   - Stay is for 3 nights → **c is true**.  
   - However, since **a is true**, **c is not evaluated**.  

4. **Check condition d**: Hotel arrival is at or after 22:00.  
   - Arrival is at 21:59 → **d is false**.  

5. **Check condition e**: First visit to the city.  
   - Lead guest has visited before → **e is false**.  

6. **Check condition f**: At least two people on the trip.  
   - Only the lead guest is traveling → **f is false**.  

**Final Decision**: The first true condition is **a**, so the hotel is **Songting Hotel**.

## Cautions
- Ensure conditions are evaluated in order.  
- Verify arrival time and transportation type against the criteria.  
- Use the default only if all conditions are false.  
- If the first true condition is **a**, avoid "Hechuan Hotel" as per the example.  
- Always prioritize the first true condition over subsequent ones.