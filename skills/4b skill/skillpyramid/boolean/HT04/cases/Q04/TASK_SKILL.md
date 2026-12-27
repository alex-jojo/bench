# Hotel Selection Based on Train Arrival

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel to book for a business trip based on the company's travel policy, considering the lead guest's train arrival, meeting time, and other trip details.

## Possible Strategies
1. **Evaluate Conditions in Order**: Check the three conditions (a, b, c) in sequence. The first true condition determines the hotel.
2. **Condition b (Train Arrival)**: If the lead guest's final intercity leg is a train (not bus, flight, or car), use this condition.
3. **Default**: If none of the three conditions are true, use the default hotel selection.

## Retrieved Lessons
- **HT-ht04-h03**: Delegates hotel selection to a shared condition-evaluation process when the lead guest's final intercity leg is a train.
- **HT-ht04-h18**: Delegates hotel selection to condition-evaluation-hotel-selection when the lead guest's final intercity leg is a train.
- **condition-evaluation-hotel-selection**: Evaluates six conditions in sequence to determine the appropriate hotel contract based on priority rules.

## Execution Checklist
1. **Check Condition b**: 
   - The lead guest's final intercity leg is a high-speed train (true in this case).
   - This condition is true, so proceed to select the hotel based on this condition.
2. **Apply Condition b**: 
   - Since the final leg is a train, use the hotel selection logic associated with condition b.
   - The default hotel is used if none of the conditions are true, but condition b is true here.

## Cautions
- **Condition Evaluation Order**: Ensure conditions are checked in the specified order (a → b → c).
- **Hotel Availability**: All four hotels are available and within budget, but the correct one is determined by the first true condition.
- **Meeting Time**: The first meeting after check-in is at 14:00, which is after 09:00, making condition a false.
- **Arrival Time**: Hotel arrival is at 00:20 on the day after check-in, which satisfies condition d (arrival at or after 22:00), but condition d is not part of the three conditions evaluated.
- **Trip Details**: Only the lead guest is traveling, making condition f false, but this is not part of the three conditions evaluated.

Current observations and environment feedback always override this skill.