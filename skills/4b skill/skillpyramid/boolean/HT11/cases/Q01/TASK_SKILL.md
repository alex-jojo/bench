# Hotel Selection Based on Train Arrival

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the contract hotel based on the lead guest's final intercity leg (train arrival) and the company's travel policy conditions.

## Possible Strategies
Evaluate conditions in order (a, b, c, d, e, f). If condition b (train arrival) is true, select Hechuan Hotel. Otherwise, use the default. Check if the lead guest's final intercity leg is a train (condition b), verify booking duration (condition c), and confirm arrival time (condition d).

## Retrieved Lessons
- HT-ht11-h20: When condition b (train arrival) is true, select Hechuan Hotel.
- HT-ht11-h08: When condition b (train arrival) is true, select Hechuan Hotel.
- HT-ht11-h13: Evaluate conditions in order, using Hechuan Hotel for conditions c or b.

## Execution Checklist
1. Check if the lead guest's final intercity leg is a train (condition b): **True** (high-speed train).
2. Verify booking duration (condition c): **False** (trip covers one night).
3. Confirm arrival time (condition d): **True** (00:20 on the day after check-in).
4. Check if it's the lead guest's first visit (condition e): **False** (has visited before).
5. Confirm at least two people are on the trip (condition f): **True** (3 travelers).

## Cautions
- Ensure condition b (train arrival) is true before applying Hechuan Hotel selection.
- If condition b is true, prioritize it over other conditions (a, c, d, e, f).
- The booking duration (condition c) is irrelevant if condition b is true.
- Arrival time (condition d) is only relevant if condition b is false.