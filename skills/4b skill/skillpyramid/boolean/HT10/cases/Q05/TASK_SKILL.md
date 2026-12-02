# Hotel Booking Decision

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel based on the company's travel policy by evaluating conditions related to meeting times, transportation mode, stay duration, and arrival timing.

## Possible Strategies
Evaluate the conditions in order (a, b, c) to determine the correct hotel. If none apply, use the default. Conditions include meeting time, transportation type, stay duration, and arrival timing.

## Retrieved Lessons
- **Condition a (meeting before 09:00):** If the first meeting starts before 09:00, select **Songting Hotel** (HT-ht10-h02, HT-ht10-h06).
- **Condition b (train arrival):** If the lead guest arrives by train, select **Yunbo Hotel** (HT-ht10-h03).
- **Condition c (3+ nights):** If the stay is three consecutive nights, select **Hechuan Hotel** (HT-ht10-h06).
- **Default (arrival after 22:00):** If arrival is after 22:00, select **Hechuan Hotel** (HT-ht10-h19).

## Execution Checklist
1. **Check meeting time:** If the first meeting starts before 09:00 (a = true), select **Songting Hotel**.
2. **Check transportation mode:** If the lead guest arrives by train (b = true), select **Yunbo Hotel**.
3. **Check stay duration:** If the booking covers at least three consecutive nights (c = true), select **Hechuan Hotel**.
4. **Default (arrival after 22:00):** If arrival is at or after 22:00 (d = true), select **Hechuan Hotel**.

## Cautions
- Conditions must be evaluated in order (a → b → c). The first true condition determines the hotel.
- Ensure all facts are applied correctly. For example, arriving by coach (b = false) and a meeting before 09:00 (a = true) prioritizes condition a.
- If the lead guest is traveling alone (f = false), this may affect the default selection but is not explicitly defined in the task.
- The correct hotel is determined by the first true condition, not by other factors like first-time visits (e = true) or arrival timing (d = true) unless they conflict with earlier conditions.