# Hotel Selection Based on Train Arrival

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the contract hotel based on the company's travel policy conditions, prioritizing the first true condition (a, b, c, d, e, f) in order. Specifically, when the lead guest arrives by train (condition b), Hechuan Hotel is selected.

## Possible Strategies
1. Evaluate conditions in strict order: a → b → c → d → e → f.
2. If condition b (train arrival) is true, select Hechuan Hotel.
3. If condition b is false, check subsequent conditions (c, d, e, f) in order.
4. If no conditions are true, use the default hotel selection.

## Retrieved Lessons
- **HT-ht11-h20**: When condition b (train arrival) is true, select Hechuan Hotel.
- **HT-ht11-h08**: Train arrival (condition b) directly maps to Hechuan Hotel.
- **HT-ht11-h13**: Conditions are evaluated in order, with Hechuan Hotel selected for conditions c or b.

## Execution Checklist
- **Check condition b**: Is the lead guest's final intercity leg a train? (Yes: high-speed train)
- **Check condition f**: Are there at least two travelers? (Yes: 3 travelers)
- **Check condition a**: Is the meeting before 09:00 on the day after check-in? (No: meeting at 14:00)
- **Check condition c**: Does the booking cover three consecutive nights? (No: one night)
- **Check condition d**: Is arrival at or after 22:00 on check-in date? (No: 20:40)
- **Check condition e**: Is this the lead guest's first visit? (No: has visited before)

## Cautions
- Conditions must be evaluated in strict order. Condition b takes precedence over later conditions.
- Arrival time (20:40) is before the 22:00 cutoff, so condition d is false.
- The trip duration (one night) makes condition c false, but condition b is true, so Hechuan Hotel is selected.
- Always verify that the first true condition aligns with the feedback semantics (correct label confirmed or ruled out).