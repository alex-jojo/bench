# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate the lead guest's travel policy conditions to select the correct hotel for a business trip.

## Possible Strategies
1. Check if the meeting starts before 09:00 on the day after check-in (condition a). If true, select the hotel based on meeting timing.
2. If condition a is false, check if the lead guest arrived by train (condition b). If true, select the hotel based on train arrival.
3. If conditions a and b are false, check if the booking covers at least three nights (condition c). If true, select the hotel based on stay duration.
4. If all previous conditions are false, use the default hotel based on arrival timing (condition d).

## Retrieved Lessons
- **Condition b (train arrival)**: When the lead guest arrives by train, the hotel is **Yunbo Hotel** (HT-ht04-h04).
- **Condition a (meeting time)**: If the meeting starts before 09:00, the hotel is **Hechuan Hotel** (HT-ht04-h06), but this does not apply here as the meeting is at 14:00.
- **Condition d (arrival timing)**: If the arrival is at or after 22:00, the default hotel is **Yunbo Hotel** (HT-ht04-h05), but this is overridden by condition b.

## Execution Checklist
1. **Check meeting time**: The meeting starts at 14:00, which is after 09:00 → condition a is false.
2. **Check travel mode**: The lead guest arrives by high-speed train → condition b is true.
3. **Check stay duration**: The trip covers one night → condition c is false.
4. **Check arrival timing**: Arrival at 00:20 the next day (after 22:00) → condition d is true, but condition b takes precedence.
5. **Check first visit**: The lead guest has visited the city before → condition e is false.
6. **Check number of travelers**: Only the lead guest is traveling → condition f is false.

## Cautions
- Conditions must be evaluated in strict order. Prioritize condition b (train arrival) over other conditions.
- If condition b is true, the hotel selection is based on train arrival, not arrival timing or meeting time.
- The default hotel (Yunbo Hotel) is used if all conditions are false, but this scenario is overridden by condition b.