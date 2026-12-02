# Hotel Selection Based on Condition Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the contract hotel based on the company's travel policy by evaluating conditions a, b, c, and d in priority order.

## Possible Strategies
1. Evaluate condition a (meeting time) first. If true, select the corresponding hotel.
2. If condition a is false, check condition b (train arrival). If true, evaluate condition d (arrival time).
3. If conditions a and b are false, check condition c (three consecutive nights). If true, select the corresponding hotel.
4. If all conditions a, b, c are false, use the default (condition d).

## Retrieved Lessons
- HT-ht11-h09: When condition a is true (meeting before 09:00), select **Yunbo Hotel**.
- HT-ht11-h10: When condition c is true (three nights), select **Hechuan Hotel** unless conditions b and d are true.
- HT-ht11-h07: When conditions b and d are true (train arrival and late check-in), select **Yunbo Hotel**.

## Execution Checklist
- **Check condition a**: Meeting starts strictly before 09:00 on the morning after check-in. 
  - If true, select **Yunbo Hotel**.
- **Check condition b**: Lead guest's final intercity leg is a train.
  - If true, check condition d (arrival at or after 22:00 on check-in date).
    - If true, select **Yunbo Hotel**.
- **Check condition c**: Booking covers at least three consecutive nights.
  - If true, select **Hechuan Hotel**.
- **Default (condition d)**: Arrival at or after 22:00 on check-in date.
  - If all previous conditions are false, select **Yunbo Hotel** (based on historical data).

## Cautions
- Ensure conditions are evaluated in strict order (a → b → c → d).
- Verify arrival time and meeting schedule against cutoff times.
- If the lead guest has visited the city before (condition e is true), it does not override condition a.
- If only one person is traveling (condition f is false), it does not override condition a.