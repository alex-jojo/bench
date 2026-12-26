# Condition-Driven Hotel Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel by evaluating prioritized conditions (a > b > c > d > e > f) and applying specific hotel mappings for each condition, defaulting to Qinglan Hotel when no conditions are met.

## Possible Strategies
1. **Evaluate condition a**: Check if the meeting starts strictly before 09:00 on the day after check-in (e.g., 08:59). If true, select from **Hechuan Hotel**, **Yunbo Hotel**, or **Songting Hotel**. 
2. **Evaluate condition b**: If the lead guest arrives via train (conventional passenger train), select **Yunbo Hotel**, **Qinglan Hotel**, **Songting Hotel**, or **Hechuan Hotel**. 
3. **Evaluate condition c**: If the booking covers at least three consecutive nights, select **Hechuan Hotel** or other hotels (untested). 
4. **Evaluate condition d**: If arrival occurs at or after 22:00 on the check-in date, select **Qinglan Hotel** or other hotels (untested). 
5. **Evaluate condition e**: If it's the lead guest's first visit, select **Yunbo Hotel** or other hotels (untested). 
6. **Evaluate condition f**: If at least two people are on the trip, select **Hechuan Hotel** or other hotels (untested). 
7. **Default**: If all conditions fail, select **Qinglan Hotel**.

## Retrieved Lessons
- **Condition a (meeting before 09:00)** is true (08:59 start time). Historical feedback rules out **Songting Hotel** for this scenario.
- **Condition b (train arrival)** is true (conventional passenger train). This aligns with **Yunbo Hotel** as a valid option.
- **Condition c (three consecutive nights)** is true, but **Hechuan Hotel** was ruled out in similar cases.
- **Default (Qinglan Hotel)** is only used when all conditions (a, b, c) are false, which is not the case here.

## Execution Checklist
1. **Check condition a**: Confirm the meeting starts at 08:59 (true). 
2. **Check condition b**: Confirm train arrival (true). 
3. **Check condition c**: Confirm three consecutive nights (true). 
4. **Check condition d**: Arrival at 21:59 (false). 
5. **Check condition e**: Lead guest has visited before (false). 
6. **Check condition f**: Two travelers (true). 
7. **Select hotel**: Use condition a's mapping (Hechuan, Yunbo, Songting) but exclude Songting due to feedback. Prioritize **Yunbo Hotel** as it satisfies both a and b, and is unruled out.

## Cautions
- **Condition a** takes precedence over **condition b**, even if both are true. 
- **Songting Hotel** is ruled out for this scenario. 
- **Hechuan Hotel** was invalidated in similar cases, so avoid it unless explicitly confirmed. 
- **Qinglan Hotel** is only used as a default when a, b, and c are false, which is not applicable here. 

Current observations and environment feedback always override this skill.