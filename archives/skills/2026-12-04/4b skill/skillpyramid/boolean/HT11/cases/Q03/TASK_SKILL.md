# Hotel Selection Based on Condition Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the contract hotel based on the first true condition from a prioritized set of criteria related to trip details and arrival logistics.

## Possible Strategies
Evaluate conditions in order of priority (a, b, c, d, e, f) to determine the first applicable rule, then select the corresponding hotel.

## Retrieved Lessons
- HT-ht11-h09: When condition a (meeting before 09:00) is true, select **Yunbo Hotel**.
- HT-ht11-h15: When condition a is true, select **Hechuan Hotel** (conflicting with HT-ht11-h09).
- HT-ht11-h07: When conditions b (train arrival) and d (arrival after 22:00) are true, select **Yunbo Hotel**.
- HT-ht11-h10: When condition c (three consecutive nights) is true, select **Hechuan Hotel**.
- train-arrival-late-check-in: When conditions b and d are true, delegate to higher-level logic.

## Execution Checklist
1. **Check condition a**: Meeting starts strictly before 09:00 on the morning after check-in.
   - The meeting is at 08:20, which is before 09:00 → **Condition a is true**.
   - **Select Yunbo Hotel** (per HT-ht11-h09) unless overridden by a higher-priority condition.
2. **Check condition b**: Lead guest’s final intercity leg is a train.
   - Arrival is by car → **Condition b is false**.
3. **Check condition c**: Booking covers at least three consecutive nights.
   - Trip is for 2 nights → **Condition c is false**.
4. **Check condition d**: Arrival time is at or after 22:00 on check-in date.
   - Arrival at 23:10 → **Condition d is true**.
5. **Check condition e**: First visit to the destination city.
   - Lead guest has visited before → **Condition e is false**.
6. **Check condition f**: At least two people on the trip.
   - Lead guest and one colleague → **Condition f is true**.

## Cautions
- Conflicting conditions (e.g., a and d) may require re-evaluation.
- Ensure arrival mode and time align with condition-specific rules.
- If condition a is true, prioritize it over other conditions (e.g., d).
- In cases of conflicting retrieved skills (e.g., HT-ht11-h09 vs. HT-ht11-h15), follow the most specific or contextually relevant rule.

Current observations and environment feedback always override this skill.