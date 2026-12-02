# Hotel Selection Based on Train Arrival

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the lead guest's intercity mode of transport (train) and group size, following the company's travel policy.

## Possible Strategies
1. Check if the lead guest arrives by train (condition b). 
2. If true, delegate to the validated rule for train arrivals (Yunbo Hotel).
3. If false, evaluate other conditions (a, c, d, e, f) in order.

## Retrieved Lessons
- **train-arrival-to-yunbo-hotel**: Select Yunbo Hotel specifically when the lead guest arrives by train.
- **HT-ht08-h18**: Use Yunbo Hotel when condition b (train arrival) is true, overriding other conditions.

## Execution Checklist
- **Check condition b (train arrival)**: The lead guest's intercity leg is a high-speed train (true).
- **Check condition a (meeting before 09:00)**: Meeting is at 14:00 (false).
- **Check condition c (booking at least three nights)**: Trip covers one night (false).
- **Check condition d (arrival at or after 22:00)**: Arrival at 20:40 (false).
- **Check condition e (first visit)**: Lead guest has visited before (true).
- **Check condition f (group size)**: 3 travelers (true).

## Cautions
- Ensure the lead guest's arrival method (train) is correctly assessed before applying the rule.
- Do not override the validated rule for train arrivals (Yunbo Hotel) unless condition b is true.
- The group size (f) is true but does not affect the selection in this case since condition b is the first true condition.