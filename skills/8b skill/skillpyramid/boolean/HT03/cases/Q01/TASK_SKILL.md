# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy by evaluating conditions a (meeting time), b (arrival method), c (trip duration), d (arrival time), e (first visit), and f (trip size) in order. The first true condition determines the hotel selection.

## Possible Strategies
1. **Check Condition a**: Determine if the meeting starts strictly before 09:00 on the day after check-in. If true, prioritize this condition.
2. **Check Condition b**: Verify if the lead guest arrived via train. If true, prioritize this condition.
3. **Check Condition c**: Confirm if the trip spans three consecutive nights. If true, prioritize this condition.
4. **Check Condition d**: Compare arrival time to 22:00 cutoff. If true, prioritize this condition.
5. **Check Condition e**: Assess if this is the lead guest's first visit. If true, prioritize this condition.
6. **Check Condition f**: Confirm if at least two people are traveling. If true, prioritize this condition.
7. **Default**: If all conditions are false, select the default hotel (Qinglan Hotel).

## Retrieved Lessons
- **Condition a (meeting before 09:00)**: When true, the correct hotel is **Qinglan Hotel** (HT-ht03-h07). Feedback rules out **Yunbo Hotel** in this scenario (HT-ht03-h15).
- **Condition b (train arrival)**: If true, prioritize **Yunbo Hotel** (train-arrival-hotel-selector). However, this scenario involves a **car arrival**, so condition b is false.
- **Condition d (arrival after 22:00)**: If true, this condition would override earlier conditions, but **condition a is true** and takes precedence.
- **Condition f (at least two people)**: True in this case, but condition a is prioritized over f.

## Execution Checklist
1. **Evaluate Condition a**: The meeting starts at 08:20, which is strictly before 09:00. **Condition a is true**.
2. **Check Condition b**: The lead guest arrived by car, so **condition b is false**.
3. **Check Condition c**: The trip is for 2 nights, so **condition c is false**.
4. **Check Condition d**: Arrival at 23:10 is after 22:00, so **condition d is true**, but it is not evaluated first.
5. **Check Condition e**: The lead guest has visited before, so **condition e is false**.
6. **Check Condition f**: At least two people are traveling, so **condition f is true**, but it is not evaluated first.
7. **Default**: If all conditions were false, select **Qinglan Hotel**, but **condition a is true**.

## Cautions
- **Condition a overrides other conditions**: Even if multiple conditions are true, **condition a takes priority** when it is the first true condition.
- **Arrival method (condition b)**: Ensure accurate interpretation of intercity leg type (car vs. train). This scenario involves a **car**, so condition b is false.
- **Feedback validation**: Incorrect feedback (e.g., ruling out **Yunbo Hotel**) must be considered when conditions conflict.

Current observations and environment feedback always override this skill.