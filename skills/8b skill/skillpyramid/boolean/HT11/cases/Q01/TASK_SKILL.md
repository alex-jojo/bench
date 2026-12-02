# Hotel Selection with Train Arrival

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the lead guest's train arrival (condition b = true) and other trip details, following the company's condition evaluation framework.

## Possible Strategies
1. Confirm the lead guest's intercity leg is a high-speed train (condition b = true)
2. Verify no higher-priority conditions (a-f) are true
3. Select Hechuan Hotel for train arrivals when conditions are met

## Retrieved Lessons
- When condition b (train arrival) is true, Hechuan Hotel is selected (train-arrival-hotel-selection)
- Conditions are evaluated in strict order: a > b > c > d > e > f (condition-evaluation-logic)
- Train arrivals override other conditions when evaluated first (ht-ht11-h06)

## Execution Checklist
- [ ] Verify intercity transport is a high-speed train (condition b = true)
- [ ] Confirm meeting time is 14:00 (after 09:00, so condition a = false)
- [ ] Check stay duration (1 night, so condition c = false)
- [ ] Validate arrival time (00:20 next day, so condition d = false)
- [ ] Confirm lead guest has visited before (condition e = false)
- [ ] Count travelers (3 people, so condition f = true)
- [ ] Select Hechuan Hotel when condition b is first true

## Cautions
- Ensure train arrival status is correctly identified
- Verify timing data for conditions a and d
- Condition f (multiple travelers) does not override condition b
- Default selection only applies if all conditions are false

Current observations and environment feedback always override this skill.