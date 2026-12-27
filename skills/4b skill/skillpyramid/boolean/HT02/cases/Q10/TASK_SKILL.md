# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel for a business trip based on the company's travel policy by evaluating six conditions related to trip details, arrival times, and guest information.

## Possible Strategies
Evaluate the six conditions (a-f) in order. The first true condition dictates the hotel selection. If none are true, use the default. Conditions are checked in strict order, with priority given to the earliest true condition.

## Retrieved Lessons
- **Condition a (meeting before 09:00)**: When true, the hotel is **Qinglan Hotel** (HT-ht02-h01, HT-ht02-h04).
- **Condition b (train arrival)**: When true, the hotel is **Hechuan Hotel** (HT-ht02-h06, HT-ht02-h17).
- **Condition d (arrival after 22:00)**: When true, the hotel is **Hechuan Hotel** (HT-ht02-h06).
- **Condition f (group size ≥ 2)**: When true, the hotel is **Yunbo Hotel** (HT-ht02-h08).

## Execution Checklist
1. **Check Condition a**: Meeting starts before 09:00 on the morning after check-in.
   - **True**: Use **Qinglan Hotel**.
   - **False**: Proceed to next condition.
2. **Check Condition b**: Lead guest arrives by train (not flight, coach, or car).
   - **True**: Use **Hechuan Hotel**.
   - **False**: Proceed to next condition.
3. **Check Condition c**: Booking covers at least three consecutive nights.
   - **True**: Use **Hechuan Hotel**.
   - **False**: Proceed to next condition.
4. **Check Condition d**: Arrival after 22:00 on check-in date.
   - **True**: Use **Hechuan Hotel**.
   - **False**: Proceed to next condition.
5. **Check Condition e**: Lead guest is visiting the city for the first time.
   - **True**: Use **Yunbo Hotel**.
   - **False**: Proceed to next condition.
6. **Check Condition f**: At least two people are on the trip.
   - **True**: Use **Yunbo Hotel**.
   - **False**: Use **Songting Hotel** (default).

## Cautions
- Conditions must be evaluated in strict order. Prioritize earlier conditions over later ones.
- Conflicts between conditions (e.g., a and d both true) are resolved by the order of evaluation.
- The default (**Songting Hotel**) is used only when all conditions are false.
- Ensure the lead guest's intercity leg type (train, flight, etc.) is correctly identified for condition b.
- Verify arrival time and meeting time against the cutoffs for conditions d and a.