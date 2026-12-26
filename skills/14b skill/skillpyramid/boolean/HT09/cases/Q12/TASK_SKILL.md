# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel from four options based on ordered condition evaluation for a business trip.

## Possible Strategies
Evaluate conditions in the sequence [a, e AND d, b, c, default], using the first true condition to select the hotel. If all conditions are false, apply the default rule.

## Retrieved Lessons
- **HT-ht09-h20**: Select Hechuan Hotel when condition d (arrival after 22:00) is true.
- **evaluate-first-true-condition-for-hotel-selection**: Conditions must be evaluated in order, with the first true condition determining the hotel.
- **HT-ht09-h12**: Select Yunbo Hotel when train arrival (b) and first visit (e) are both true.

## Execution Checklist
1. Parse the trip details to determine truth values for conditions a-f:
   - **a**: Meeting starts before 09:00 on the morning after check-in? (False: meeting at 14:00)
   - **e AND d**: First visit (e) and arrival after 22:00 (d)? (False: e is false, arrival at 20:40)
   - **b**: Final intercity leg is a train? (False: arrival by flight)
   - **c**: Booking covers ≥3 consecutive nights? (False: only one night)
2. If any condition is true, select the corresponding hotel:
   - **a** → Hechuan Hotel
   - **e AND d** → Qinglan Hotel (if applicable)
   - **b** → Yunbo Hotel
   - **c** → Qinglan Hotel
3. If all conditions are false, apply the default rule (Songting Hotel).

## Cautions
- Strictly follow the evaluation order: a → e AND d → b → c → default.
- Condition d depends on arrival time cutoff (22:00). Arriving at 20:40 makes d false.
- Flight arrival (b = false) excludes train-based hotel rules.
- Default to Songting Hotel when all conditions are false.

Current observations and environment feedback always override this skill.