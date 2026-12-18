# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on company travel policy conditions and trip details

## Possible Strategies
1. Check if the first meeting starts before 09:00 (condition a) - **True** (08:30)
2. Verify if the lead guest arrived by train (condition b) - **True** (high-speed train)
3. Confirm if the stay includes three consecutive nights (condition c) - **False** (one night)
4. Use default policy if all conditions are false

## Retrieved Lessons
- When condition a (early meeting) is true and train arrival (b) is true, **Yunbo Hotel** is selected
- Condition evaluation follows strict order: a > b > c
- Qinglan Hotel is excluded when condition a is true
- Arrival time (d) and first visit (e) are secondary factors

## Execution Checklist
- Check meeting start time: 08:30 satisfies condition a (true)
- Verify arrival method: High-speed train satisfies condition b (true)
- Confirm stay duration: One night (condition c false)
- Evaluate arrival time: 23:00 satisfies condition d (true) but not considered due to condition a priority
- Check first visit: Lead guest's first visit (condition e true) but not overriding

## Cautions
- Condition a takes precedence over condition b
- Arrival time (d) and first visit (e) are secondary factors
- Default policy applies only if all conditions are false
- Avoid selecting Qinglan Hotel when condition a is true

Current observations and environment feedback always override this skill.