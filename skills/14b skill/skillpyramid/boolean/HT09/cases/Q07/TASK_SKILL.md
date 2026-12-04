# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate company travel policy conditions to select the appropriate contract hotel from four options

## Possible Strategies
1. Check if meeting starts before 09:00 (condition a) and select Songting Hotel if true
2. If not, check if arrival is after 22:00 (condition d) and by train (condition b), selecting Hechuan Hotel
3. If not, check if first visit to city (condition e), selecting Yunbo Hotel
4. Default to Qinglan Hotel if none of the above conditions are met

## Retrieved Lessons
- When lead guest arrives by train after 22:00 (conditions b and d), select Hechuan Hotel
- When lead guest is visiting the city for the first time (condition e), select Yunbo Hotel
- When meeting starts before 09:00 (condition a), select Songting Hotel

## Execution Checklist
1. Verify meeting starts before 09:00 (08:20 in this case) - condition a is true
2. If a is true, select Songting Hotel
3. If a is false, check arrival time (23:10) and transportation method (train) - conditions b and d are true
4. If b and d are true, select Hechuan Hotel
5. If both a and b/d are false, check if first visit (e is true) - select Yunbo Hotel
6. If all conditions are false, default to Qinglan Hotel

## Cautions
- Always evaluate conditions in the specified order (a → d → e)
- Confirm that "traveling alone" correctly negates the minimum two people requirement (condition f)
- Ensure arrival time is interpreted as local time at destination
- Default to Qinglan Hotel only when all conditions fail

Current observations and environment feedback always override this skill.