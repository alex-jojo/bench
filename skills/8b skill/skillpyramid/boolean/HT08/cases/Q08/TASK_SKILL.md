# Hotel Selection Based on Trip Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy by evaluating conditions a (meeting time), b (arrival transport), c (nights), and d (arrival time) in sequence. If all are false, use the default option.

## Possible Strategies
1. **Check Condition a**: If the meeting starts strictly before 09:00 on the day after check-in (e.g., 08:20), select **Songting Hotel**.
2. **Check Condition b**: If the lead guest arrives by train (not coach, flight, or car), evaluate further.
3. **Check Condition c**: If the booking covers at least three consecutive nights (e.g., 5 nights), select **Hechuan Hotel**.
4. **Check Condition d**: If arrival is at or after 22:00 on the check-in date (e.g., 23:10), prioritize hotels with late-check-in policies.
5. **Check Condition e**: If this is the lead guest's first visit to the city, override other conditions and select **Hechuan Hotel**.
6. **Default**: If none of the above apply, select the default hotel (e.g., **Qinglan Hotel**).

## Retrieved Lessons
- **HT-ht08-h17**: Prioritize **Hechuan Hotel** when e = true (first visit).
- **HT-ht08-h01**: Train arrival (b = true) requires evaluating conditions a → b → c.
- **hotel-selection-a**: Select **Songting Hotel** when a = true (meeting before 09:00).
- **HT-ht08-h10**: Select **Hechuan Hotel** when c = true (three+ consecutive nights).

## Execution Checklist
1. **Check for first visit (e = true)**: If true, select **Hechuan Hotel** immediately.
2. **Evaluate meeting time (a)**: If meeting starts before 09:00 (e.g., 08:20), select **Songting Hotel**.
3. **Check arrival transport (b)**: If train arrival, proceed to evaluate conditions a → b → c.
4. **Verify consecutive nights (c)**: If 5 nights, select **Hechuan Hotel**.
5. **Check arrival time (d)**: If arrival after 22:00 (e.g., 23:10), prioritize hotels with late-check-in policies.
6. **Default**: If all conditions fail, select **Qinglan Hotel**.

## Cautions
- **Condition Order**: Always evaluate a → b → c in sequence. Even if multiple conditions are true, the first true condition determines the hotel.
- **First Visit Priority**: Condition e (first visit) overrides all other conditions if true.
- **Dynamic Policies**: Ensure the company's policy explicitly defines how to handle overlapping conditions (e.g., e = true with a = true).
- **Group Size**: If f = true (group >1), re-evaluate conditions for shared accommodations.

Current observations and environment feedback always override this skill.