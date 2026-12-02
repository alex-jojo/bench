# Hotel Selection with Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel by evaluating conditions in the order of priority (a > b > c > d > e > f) and selecting the hotel associated with the first true condition. If all conditions are false, use the default option.

## Possible Strategies
1. **Check Condition a**: A meeting starts strictly before 09:00 on the day after check-in. In this case, the first meeting is at 08:20, so condition a is true.
2. **Check Condition b**: The lead guest's intercity leg is by train. The lead guest arrives by car, so condition b is false.
3. **Check Condition c**: The booking covers at least three consecutive nights. The trip is for 2 nights, so condition c is false.
4. **Check Condition d**: Arrival time is after 22:00 on the check-in date. The arrival is at 23:10, so condition d is true.
5. **Check Condition e**: This is the lead guest's first visit. The lead guest has visited before, so condition e is false.
6. **Check Condition f**: At least two people are on the trip. There are two people, so condition f is true.

The first true condition is **a**, so the hotel selection is based on condition a.

## Retrieved Lessons
- **Condition a** (meeting before 09:00) maps to **Songting Hotel** based on the example in the `hotel-selection-for-condition-a` skill.
- **Condition b** (train arrival) maps to **Hechuan Hotel** (from `train-arrival-hotel-selection`), but this is not applicable here.
- **Condition c** (three consecutive nights) maps to **Hechuan Hotel** (from `ht-ht11-h10`), but this is not applicable here.
- **Condition d** (arrival after 22:00) and **e** (first visit) are false.
- **Condition f** (multiple travelers) is true but not prioritized over condition a.

## Execution Checklist
1. **Verify Condition a**: Confirm the meeting starts at 08:20 (before 09:00).
2. **Check for Higher-Priority Conditions**: Ensure no earlier condition (a-f) overrides the selection.
3. **Select Hotel**: Use the hotel mapped to condition a, which is **Songting Hotel**.

## Cautions
- **Condition Priority**: Always evaluate conditions in the order a > b > c > d > e > f.
- **Default Option**: If all conditions are false, use the default hotel (not specified here, but typically Qinglan Hotel).
- **Arrival Time**: Condition d is true but not prioritized over condition a.

Current observations and environment feedback always override this skill.