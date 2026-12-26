# Hotel Booking Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel based on the company's travel policy by evaluating the first true condition from a, b, c, or the default.

## Possible Strategies
1. **Condition a**: Check if the meeting starts strictly before 09:00 on the morning after check-in. If true, use this condition.
2. **Condition b**: Check if the lead guest's final intercity leg is a train (not flight, bus, or car). If true, use this condition.
3. **Condition c**: Check if the stay covers at least three consecutive nights. If true, use this condition.
4. **Default**: If all conditions are false, select the default hotel.

## Retrieved Lessons
- **HT-ht01-h08**: If condition a is true (meeting at 08:30), the hotel is not Hechuan.
- **HT-ht01-h20**: If condition c is true (three nights), the hotel is Hechuan.
- **HT-ht01-h12**: If all conditions are false, the default is Qinglan.

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 on the morning after check-in.
   - If true, use the hotel determined by this condition (not Hechuan).
2. **Check condition b**: Final intercity leg is a train (not flight, bus, or car).
   - If true, use the hotel determined by this condition (not Songting).
3. **Check condition c**: Stay covers at least three consecutive nights.
   - If true, select Hechuan Hotel.
4. **Default**: If all conditions are false, select Qinglan Hotel.

## Cautions
- Prioritize the first true condition.
- Avoid assuming hotel mappings without explicit rules.
- Current observations and environment feedback always override this skill.