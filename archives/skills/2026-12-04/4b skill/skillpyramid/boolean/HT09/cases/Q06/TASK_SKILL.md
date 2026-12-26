# Hotel Selection Based on Train Arrival

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the lead guest's train arrival and trip conditions, following the company's travel policy.

## Possible Strategies
1. Check if the lead guest's final intercity leg is a train (condition b). If true, select Hechuan Hotel as per the policy.
2. If condition b is false, evaluate other conditions in order (a, c, d, e, f) to determine the first true condition.
3. Use the default hotel (Qinglan Hotel) if no conditions apply.

## Retrieved Lessons
- **HT-ht09-h09**: Select Hechuan Hotel when condition b (train arrival) is true.
- **evaluate-first-true-condition-for-hotel**: Evaluate conditions a-f in priority order to determine the first true condition.
- **HT-ht09-h17**: Use the first true condition (a-f) to select the hotel or default.

## Execution Checklist
1. **Check condition b**: The lead guest's final intercity leg is a high-speed train (true).
2. **Select Hechuan Hotel**: Since condition b is true, Hechuan Hotel is the correct choice.
3. **Verify other conditions**: 
   - Condition a (meeting before 09:00): False (meeting at 14:00).
   - Condition c (≥3 nights): False (only one night booked).
   - Condition d (arrival ≥22:00): True (arrival at 00:20 next day), but condition b takes precedence.
   - Condition e (first visit): False (guest has visited before).
   - Condition f (≥2 travelers): True (3 travelers), but condition b is checked first.

## Cautions
- Ensure the lead guest's arrival time and meeting time are correctly interpreted.
- Confirm the number of travelers is accurately counted.
- If condition b is false, follow the priority order (a, c, d, e, f) to determine the first true condition.
- The default hotel (Qinglan) is used only when no conditions apply.