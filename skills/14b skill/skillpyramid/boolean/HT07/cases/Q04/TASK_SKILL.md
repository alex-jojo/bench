# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel from four options based on conditions related to arrival time, meeting schedule, transportation mode, and trip duration, using fallback rules when conditions are unmet.

## Possible Strategies
Evaluate conditions in order: 
1. Check if the first meeting after check-in starts before 09:00 (condition a).
2. Check if the lead guest's final intercity leg is a train (condition b) and whether the stay is not for three nights (condition c).
3. Check if arrival is at or after 22:00 on the check-in date (condition d).
4. If all conditions fail, select the default hotel (Qinglan Hotel).

## Retrieved Lessons
- HT-ht07-h08: Early meetings (a = true) trigger Songting Hotel.
- HT-ht07-h15: Three-night stays (c = true) trigger Yunbo Hotel.
- default-hotel-selection: Qinglan Hotel is the fallback when no conditions apply.

## Execution Checklist
1. **Condition a**: Determine if the first meeting starts strictly before 09:00 on the day after check-in. If true, select **Songting Hotel**.
2. **Condition b**: Check if the final intercity leg is a train (high-speed or conventional). If true, and **Condition c** is false (stay is not three nights), select **Hechuan Hotel**.
3. **Condition d**: Compare arrival time to 22:00 on the check-in date. If arrival is at or after 22:00, select **Yunbo Hotel**.
4. **Default**: If none of the above conditions apply, select **Qinglan Hotel**.

## Cautions
- Ensure local time references are correctly interpreted.
- Correctly classify transportation modes (train vs. car/bus).
- Default selection only applies when all primary conditions (a, b, c, d) are explicitly false.
- Do not override conditions d, e, or f if they are true.

Current observations and environment feedback always override this skill.