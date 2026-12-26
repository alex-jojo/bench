# Hotel Selection with Train Arrival

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the correct hotel based on the lead guest's intercity train arrival (condition b = true) and evaluates conditions in priority order (a > b > c > d > e > f).

## Possible Strategies
1. Check if the lead guest's final intercity leg is a train (condition b)
2. Verify meeting time (condition a) and stay duration (condition c)
3. Evaluate arrival time (condition d) and first visit status (condition e)
4. Confirm group size (condition f)
5. Use Hechuan Hotel when condition b is true and no higher-priority condition is met

## Retrieved Lessons
- When condition b (train arrival) is true, Hechuan Hotel is selected (train-arrival-hotel-selection)
- Conditions must be evaluated in strict order (condition-evaluation-logic)
- Exclude Yunbo Hotel only when condition a is true (hotel-selection-with-condition-a-exclusion)

## Execution Checklist
- [ ] Confirm lead guest's final intercity leg is a train (high-speed train in this case)
- [ ] Verify meeting time is after 09:00 (14:00 in this case) - condition a is false
- [ ] Check stay duration (1 night) - condition c is false
- [ ] Compare arrival time (20:40) with 22:00 - condition d is false
- [ ] Confirm first visit status (e = true) - condition e is true but lower priority
- [ ] Check group size (3 travelers) - condition f is true but lower priority
- [ ] Select Hechuan Hotel when condition b is true and no higher-priority condition is met

## Cautions
- Ensure condition evaluation order is strictly enforced (a > b > c > d > e > f)
- Accurately parse arrival times and meeting schedules
- Do not override condition-evaluation-logic's prioritization
- The default selection (Qinglan Hotel) only applies if all conditions are false

Current observations and environment feedback always override this skill.