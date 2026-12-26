# Hotel Selection Based on Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy by evaluating conditions a, b, c, and default rules.

## Possible Strategies
1. **Check Meeting Time (Condition a)**: Determine if the meeting starts strictly before 09:00 on the day after check-in.
2. **Verify Intercity Transport (Condition b)**: Confirm if the lead guest's final intercity leg is a train.
3. **Assess Stay Duration (Condition c)**: Check if the booking covers at least three consecutive nights.
4. **Evaluate Arrival Time (Condition d)**: Compare arrival time with 22:00 on the check-in date.
5. **Confirm First Visit (Condition e)**: Verify if this is the lead guest's first visit.
6. **Check Party Size (Condition f)**: Ensure at least two people are on the trip.

## Retrieved Lessons
- **Condition a (Meeting Before 09:00)**: If true, select Songting Hotel. However, in this case, the meeting is at 14:00, so condition a is false.
- **Condition b (Train Arrival)**: False, as the lead guest arrives via flight.
- **Condition c (Three Nights)**: False, as the trip covers one night.
- **Condition d (Arrival Time)**: False, as arrival is at 20:40 (before 22:00).
- **Condition e (First Visit)**: True, as the lead guest is visiting for the first time.
- **Condition f (Party Size)**: True, with three travelers.

## Execution Checklist
1. **Check Condition a**: The meeting is at 14:00, which is after 09:00 → **False**.
2. **Check Condition b**: Final intercity leg is a flight → **False**.
3. **Check Condition c**: Trip covers one night → **False**.
4. **Check Condition d**: Arrival at 20:40 (before 22:00) → **False**.
5. **Check Condition e**: Lead guest's first visit → **True**.
6. **Check Condition f**: Three travelers → **True**.

Since conditions a, b, and c are false, the default rule applies. Based on the retrieved skills, the default selection aligns with **Qinglan Hotel** when no higher-priority conditions are met.

## Cautions
- Ensure the evaluation order strictly follows a > b > c > d.
- The default selection assumes no conflicting conditions override the default rule.
- Verify that the lead guest's first visit (condition e) and party size (condition f) are considered in the default logic.
- If any condition parameters change, re-evaluate the prioritized order.

Current observations and environment feedback always override this skill.