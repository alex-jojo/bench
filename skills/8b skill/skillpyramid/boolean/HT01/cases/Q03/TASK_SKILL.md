# Hotel Selection Based on Condition Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate hotel based on the first true condition among a (meeting before 09:00), b (train arrival), and c (3-night stay) in priority order (a > b > c). If all conditions are false, the default hotel is selected.

## Possible Strategies
1. **Check condition a**: If the first meeting starts strictly before 09:00 on the day after check-in, select the hotel associated with this condition.
2. **Check condition b**: If the lead guest arrives via train (final intercity leg is a train), select Qinglan Hotel.
3. **Check condition c**: If the booking covers at least three consecutive nights, select the hotel associated with this condition.
4. **Default**: If all conditions are false, select Qinglan Hotel as the default.

## Retrieved Lessons
- **Condition a (meeting before 09:00)**: When true, the hotel selection is determined by the shared condition-evaluation-priority framework. The default hotel is Qinglan Hotel if no higher-priority condition applies.
- **Condition b (train arrival)**: When true, Qinglan Hotel is selected (as per hotel-selection-train-arrival and HT-ht01-h13 skills).
- **Condition c (3-night stay)**: When true, the hotel selection is determined by the shared condition-evaluation-priority framework. The default hotel is Qinglan Hotel if no higher-priority condition applies.

## Execution Checklist
- **Check condition a**: Verify if the first meeting starts strictly before 09:00 on the day after check-in. If true, proceed to select the associated hotel.
- **Check condition b**: Confirm if the lead guest's final intercity leg is a train. If true, select Qinglan Hotel.
- **Check condition c**: Ensure the booking covers at least three consecutive nights. If true, proceed to select the associated hotel.
- **Default**: If all conditions are false, select Qinglan Hotel.

## Cautions
- Conditions must be evaluated in strict priority order (a > b > c). Do not override this order.
- The default hotel (Qinglan Hotel) is only used when all conditions are false.
- Train arrival (b) and 3-night stay (c) conditions may interact with other factors, but the priority order must be maintained.
- If condition a is true, the associated hotel selection must be determined using the shared condition-evaluation-priority framework.

Current observations and environment feedback always override this skill.