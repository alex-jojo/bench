# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the lead guest's travel conditions, prioritizing the first true condition among a, b, c, and default.

## Possible Strategies
Evaluate the three conditions (a, b, c) in order. If any is true, apply the corresponding rule. If all are false, use the default. Conditions are: a (meeting time), b (train arrival), c (nights), and default (arrival time).

## Retrieved Lessons
- **HT-ht08-h18**: When condition b (train arrival) is true, delegate to the train-arrival-to-yunbo-hotel skill, which selects Yunbo Hotel.
- **train-arrival-to-yunbo-hotel**: Select Yunbo Hotel specifically when the lead guest arrives by train.
- **HT-ht08-h13**: When condition b (train arrival) is true, delegate to the validated rule for Yunbo Hotel selection.
- **HT-ht08-h10**: Select Hechuan Hotel when e (first visit) and d (arrival time) are both true, after confirming condition b (train arrival) is false.

## Execution Checklist
1. **Check condition a**: Meeting starts strictly before 09:00 on the morning after check-in. The meeting is at 08:20, so **a is true**.
2. **Check condition b**: Lead guest arrives by train. The intercity leg is a train, so **b is true**.
3. **Check condition c**: Booking covers at least three consecutive nights. The lead guest is traveling for 5 nights, so **c is true**.
4. **Check default (d)**: Arrival at or after 22:00 on check-in date. The lead guest arrives at 23:10, so **d is true**.
5. **Evaluate conditions in order**: 
   - **a is true**, but the rule for a is not explicitly defined. However, since **b is true** (train arrival), delegate to the train-arrival-to-yunbo-hotel skill.
   - **b is true**, so select **Yunbo Hotel** based on the train arrival rule.

## Cautions
- Ensure conditions are evaluated in order. Prioritize a over b and c.
- Verify arrival time and meeting time constraints.
- If condition b (train arrival) is true, delegate to the train-arrival-to-yunbo-hotel skill, which selects Yunbo Hotel.
- If condition d is true and condition b is false, check e (first visit) and f (group size) to determine the hotel.