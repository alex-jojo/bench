# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy, prioritizing train arrivals and meeting times.

## Possible Strategies
Evaluate the conditions in order (a, b, c, d, e, f) and select the first true condition. If none apply, use the default. Prioritize train arrivals (condition b) for Hechuan Hotel.

## Retrieved Lessons
- HT-ht09-h01 (train arrival → Hechuan)
- HT-ht09-h06 (condition-based selection)
- select-hechuan-on-train-arrival (train arrival logic)

## Execution Checklist
1. **Check condition b (train arrival):** The lead guest's final intercity leg is a high-speed train, so condition b is true.
2. **Apply train arrival rule:** Since condition b is true, select Hechuan Hotel as per the shared rule for train arrivals.
3. **Verify other conditions:** 
   - Condition a (meeting before 09:00) is false (meeting at 14:00).
   - Condition c (three nights) is false (trip is for one night).
   - Condition d (arrival after 22:00) is true (arrival at 00:20 the next day).
   - Condition e (first visit) is false (guest has visited before).
   - Condition f (at least two people) is false (only the lead guest is traveling).
4. **Confirm priority:** Condition b is evaluated first and overrides other conditions.

## Cautions
- Ensure conditions are evaluated in strict order. Trip duration (one night) does not override condition b if train arrival is confirmed.
- If condition b is true, Hechuan Hotel is selected regardless of other conditions.
- The arrival time (00:20) satisfies condition d, but condition b takes precedence.