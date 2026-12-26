# Hotel Selection Based on Trip Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the contract hotel for a business trip based on the lead guest's itinerary, arrival conditions, and travel mode.

## Possible Strategies
1. Evaluate the six conditions (a, b, c, d, e, f) in order. The first true condition determines the hotel.
2. If no condition is true, use the default hotel selection.
3. Use the lead guest's first visit (e), trip duration (c), and arrival time (d) as key factors.

## Retrieved Lessons
- **HT-ht03-h15**: Select Songting Hotel when a meeting starts before 09:00 on the day after check-in.
- **HT-ht03-h16**: Select Hechuan Hotel when the booking covers at least three nights (c) and the lead guest is visiting for the first time (e), but only if the final intercity leg is a train (b is true).
- **HT-ht03-h05**: Use the first true condition (a, c, d, e, f) or delegate to train-arrival-hotel-selection if condition b is true.

## Execution Checklist
1. **Check Condition a**: Is the meeting scheduled before 09:00 on the morning after check-in?  
   - If true, select **Songting Hotel**.
2. **Check Condition b**: Is the final intercity leg a train?  
   - If true, select **Hechuan Hotel**.
3. **Check Condition c**: Does the booking cover at least three consecutive nights?  
   - If true, proceed to next check.
4. **Check Condition d**: Is the hotel arrival at or after 22:00 on the check-in date?  
   - If true, proceed to next check.
5. **Check Condition e**: Is this the lead guest's first visit to the city?  
   - If true, proceed to next check.
6. **Check Condition f**: Are at least two people on the trip?  
   - If true, proceed to next check.
7. **Default**: If no conditions are true, select the hotel based on the most relevant criteria (e.g., first visit, trip duration).

## Cautions
- Ensure the lead guest's arrival time and meeting schedule are correctly aligned with the check-in date.
- Verify that the final intercity leg mode (train, flight, etc.) is accurately determined.
- If the lead guest is alone (f is false), the default selection may prioritize hotels with availability for single travelers.
- Always override conditions if the lead guest's travel mode (e.g., flight) contradicts the expected logic for a specific hotel.