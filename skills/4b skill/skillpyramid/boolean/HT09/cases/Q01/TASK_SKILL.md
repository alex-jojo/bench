# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the first true condition (a-f) according to the company's travel policy.

## Possible Strategies
1. Evaluate conditions a-f in order of priority.
2. Apply the hotel rule associated with the first true condition.
3. Use the default hotel if no conditions are true.

## Retrieved Lessons
- HT-ht09-h01: Use condition b (train arrival) for hotel selection.
- HT-ht09-h09: Select Hechuan Hotel when condition b (train arrival) is true.
- HT-ht09-h11: Select Songting Hotel when condition a (early meeting) is true.
- evaluate-first-true-condition-for-hotel: Check conditions in sequence and apply the first true condition's rule.

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 on the morning after check-in.
   - Meeting at 08:45 → **a = true**.
2. **Check condition b**: Final intercity leg is a train.
   - Route is a flight → **b = false**.
3. **Check condition c**: Booking covers at least three nights.
   - Trip covers one night → **c = false**.
4. **Check condition d**: Arrival at or after 22:00 on check-in date.
   - Arrival at 20:40 → **d = false**.
5. **Check condition e**: First visit to the destination.
   - Lead guest has visited before → **e = false**.
6. **Check condition f**: At least two people on the trip.
   - Only lead guest → **f = false**.

**First true condition is a (meeting before 09:00)** → Select **Songting Hotel**.

## Cautions
- Always evaluate conditions in strict priority order (a-f).
- If multiple conditions are true, prioritize the first one in the sequence.
- Ensure the default hotel is used only when all conditions are false.
- Verify that the selected hotel aligns with the condition's rule.