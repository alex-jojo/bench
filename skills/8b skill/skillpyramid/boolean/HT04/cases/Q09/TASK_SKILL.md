# Hotel Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on prioritized conditions (a > b > c > d > e > f) and company policy, using the first true condition or the default if all are false.

## Possible Strategies
1. **Evaluate condition a**: Check if the meeting starts strictly before 09:00 on the day after check-in. If true, select the hotel linked to condition a.
2. **Evaluate condition b**: If the lead guest arrives via train, select the hotel linked to condition b.
3. **Evaluate condition c**: If the booking covers at least three consecutive nights, select the hotel linked to condition c.
4. **Evaluate condition d**: If arrival occurs at or after 22:00 on the check-in date, select the hotel linked to condition d.
5. **Evaluate condition e**: If it's the lead guest's first visit, select the hotel linked to condition e.
6. **Evaluate condition f**: If at least two people are on the trip, select the hotel linked to condition f.
7. **Default**: If all conditions are false, select Qinglan Hotel.

## Retrieved Lessons
- **Condition a** (meeting before 09:00): True (meeting at 08:20). Historical feedback rules out Hechuan Hotel for this condition.
- **Condition b** (train arrival): True (intercity train). However, condition a takes precedence.
- **Condition c** (three consecutive nights): False (two nights).
- **Condition d** (arrival after 22:00): True (23:10 arrival). However, condition a is evaluated first.
- **Condition e** (first visit): False (lead guest has visited before).
- **Condition f** (multiple travelers): True (lead guest and one colleague). However, condition a is evaluated first.

## Execution Checklist
- **Check meeting time**: Confirm the first meeting starts strictly before 09:00 (08:20 is true).
- **Check arrival method**: Confirm arrival via train (true).
- **Check stay duration**: Confirm stay is two nights (condition c is false).
- **Check arrival time**: Confirm arrival at 23:10 (condition d is true, but a is prioritized).
- **Check first visit status**: Confirm lead guest has visited before (condition e is false).
- **Check group size**: Confirm at least two people (condition f is true, but a is prioritized).
- **Select hotel**: Use the first true condition (a) and exclude Hechuan Hotel based on historical feedback. The correct hotel for condition a is **Yunbo Hotel**.

## Cautions
- **Condition a mapping**: Historical feedback rules out Hechuan Hotel for condition a, but Songting Hotel was also ruled out in similar scenarios. Yunbo Hotel is the most likely correct option.
- **Priority order**: Always prioritize conditions in the order a > b > c > d > e > f. Do not override earlier conditions with later ones.
- **Default fallback**: Use Qinglan Hotel only when all conditions (a, b, c) are false. In this case, condition a is true, so the default is not applicable.

Current observations and environment feedback always override this skill.