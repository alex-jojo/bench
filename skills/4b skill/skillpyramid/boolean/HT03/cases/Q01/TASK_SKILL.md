# Hotel Selection Based on Travel Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the lead guest's travel conditions, prioritizing the first true condition (a, b, c, d, e, f) in order. If none are true, use the default.

## Possible Strategies
1. Evaluate condition **a** (meeting before 09:00 on day after check-in). If true, select Songting Hotel.
2. If **a** is false, check condition **b** (train arrival). If true, select Hechuan Hotel.
3. If **b** is false, check condition **c** (three consecutive nights). If true, select based on **c**.
4. If **c** is false, check condition **d** (arrival after 22:00). If true, select based on **d**.
5. If **d** is false, check condition **e** (first visit). If true, select based on **e**.
6. If **e** is false, check condition **f** (at least two people). If true, select based on **f**.
7. If all are false, use the default (Qinglan Hotel).

## Retrieved Lessons
- **HT-ht03-h15**: Select Songting Hotel when **a** is true and **b** is false.
- **HT-ht03-h03**: Use car arrival method (b = false) and evaluate **a**, **c**, **d**, **e**, **f** in order.
- **train-arrival-hotel-selection**: Select Hechuan Hotel when **b** is true (train arrival).

## Execution Checklist
- **Check condition a**: Meeting starts before 09:00 on day after check-in. (True in this case)
- **Check condition b**: Final intercity leg is a train. (False, arrived by car)
- **Check condition c**: Booking covers at least three consecutive nights. (False, only 2 nights)
- **Check condition d**: Arrival at or after 22:00. (True, 23:10 arrival)
- **Check condition e**: First visit to destination. (False, visited before)
- **Check condition f**: At least two people on trip. (True, lead guest + colleague)

## Cautions
- Ensure conditions are evaluated in the correct order (a → b → c → d → e → f).
- Verify the lead guest's arrival method (car vs. train) to determine **b**.
- If **a** is true, Songting Hotel is selected unless **b** is also true.
- If all conditions are false, default to Qinglan Hotel.
- Current observations and environment feedback always override this skill.