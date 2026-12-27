# Hotel Selection Based on Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the appropriate hotel contract based on the company's travel policy by evaluating six conditions in priority order.

## Possible Strategies
1. Evaluate condition a (meeting before 09:00) first. If true, select the hotel based on this condition.
2. If condition a is false, evaluate condition b (train arrival). If true, select the hotel based on this condition.
3. If condition b is false, evaluate condition c (three nights). If true, select the hotel based on this condition.
4. If condition c is false, evaluate condition d (arrival after 22:00). If true, select the hotel based on this condition.
5. If condition d is false, evaluate condition e (first visit). If true, select the hotel based on this condition.
6. If condition e is false, evaluate condition f (at least two travelers). If true, select the hotel based on this condition.
7. If all conditions are false, default to the fourth option.

## Retrieved Lessons
- **HT-ht04-h07**: Delegates hotel selection to the shared condition evaluation system when condition a (meeting before 09:00) is true.
- **HT-ht04-h03**: Delegates hotel selection to the shared condition evaluation system when condition b (train arrival) is true.
- **HT-ht04-h18**: Delegates hotel selection to the shared condition evaluation system when condition b (train arrival) is true.
- **condition-evaluation-hotel-selection**: Evaluates conditions a-f in sequence to determine the correct hotel, applying the first true condition.
- **HT-ht04-h08-revised**: Uses the shared condition evaluation logic for business trip itineraries.

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 on the day after check-in. The meeting starts at 08:30, so condition a is true.
2. **Check condition b**: Final intercity leg is a train. The route is a high-speed train, so condition b is true.
3. **Check condition c**: Booking covers at least three consecutive nights. The stay is for 3 nights, so condition c is true.
4. **Check condition d**: Arrival at or after 22:00 on check-in date. The arrival is at 23:00, so condition d is true.
5. **Check condition e**: Lead guest's first visit to destination. The lead guest is visiting for the first time, so condition e is true.
6. **Check condition f**: At least two travelers on trip. There are 2 travelers, so condition f is true.

Since condition a is the first true condition, the hotel selection is based on condition a's rule.

## Cautions
- Conditions must be evaluated in strict order (a-f).
- Ensure all factual parameters (arrival time, meeting time, transportation mode, etc.) are correctly mapped to their respective conditions.
- If all conditions are false, the default hotel (fourth option) is selected.
- The shared condition evaluation system must be used to determine the correct hotel based on the first true condition.