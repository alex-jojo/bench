# Hotel Selection Policy Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the company's travel policy by evaluating conditions a (early meeting), b (train arrival), and c (consecutive nights) in sequence. If all conditions are false, use the default policy.

## Possible Strategies
1. Check if the meeting starts before 09:00 (condition a) 
2. Verify if the lead guest arrived by train (condition b)
3. Confirm if the booking covers at least three consecutive nights (condition c)
4. Use the first true condition to determine the hotel

## Retrieved Lessons
- When condition a is true (meeting before 09:00), prioritize hotels aligned with early morning meetings
- Train arrival (condition b) requires special handling but is secondary to condition a
- Consecutive nights (condition c) requires minimum 3 nights and excludes Qinglan Hotel
- Default hotel is Hechuan when all conditions are false

## Execution Checklist
1. **Check condition a**: Meeting starts at 08:20 (before 09:00) → **True**
2. **Check condition b**: Arrived by intercity train → **True** (but secondary to a)
3. **Check condition c**: 5-night stay (≥3 consecutive nights) → **True**
4. **Evaluate priority**: Condition a is the first true condition
5. **Select hotel**: Based on condition a prioritization (not Hechuan as previously marked incorrect)

## Cautions
- Condition a takes precedence over b and c
- Train arrival (b) only applies to trains, not other transport
- Consecutive nights (c) requires minimum 3 nights
- Default hotel (Hechuan) is only used when all conditions are false

Current observations and environment feedback always override this skill.