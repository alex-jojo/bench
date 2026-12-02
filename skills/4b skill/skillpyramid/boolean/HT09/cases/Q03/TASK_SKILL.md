# Hotel Selection Based on First True Condition

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the contract hotel based on the first true condition (a-f) from the company's travel policy.

## Possible Strategies
Evaluate conditions a-f in order. The first true condition dictates the hotel selection. If none are true, use the default.

## Retrieved Lessons
- **evaluate-first-true-condition-for-hotel**: Evaluates conditions a-f in order to determine the first true condition.
- **HT-ht09-h17**: Determines the contract hotel based on the first true condition among a-f.

## Execution Checklist
1. **Check Condition a**: Meeting starts strictly before 09:00 on the morning after check-in.  
   - False (meeting starts at 09:30).
2. **Check Condition b**: Final intercity leg is a train.  
   - False (flight into the city).
3. **Check Condition c**: Booking covers at least three consecutive nights.  
   - True (3-night stay).
4. **Check Condition d**: Arrival at or after 22:00 on check-in date.  
   - True (arrival at 23:00).
5. **Check Condition e**: First visit to the destination city.  
   - True (lead guest is visiting for the first time).
6. **Check Condition f**: At least two people on the trip.  
   - False (only the lead guest is traveling).

Since condition **c** is the first true condition, the hotel is selected based on condition **c**. According to the company's policy, a 3-night stay corresponds to the **Hechuan Hotel**.

## Cautions
- Ensure the first true condition is evaluated in order (a → b → c → d → e → f).
- If none of the conditions are true, use the default hotel.
- The default is only used if all conditions are false.