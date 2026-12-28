# Hotel Selection Based on Trip Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel for a business trip based on the company's travel policy by evaluating the trip's conditions in order (a, b, c) and applying the first true condition. If none are true, use the default.

## Possible Strategies
1. Check if condition a (meeting before 09:00 on the morning after check-in) is true. If true, select Songting Hotel.
2. If condition a is false, check condition b (intercity travel mode is train). If true, select Hechuan Hotel.
3. If condition b is false, check condition c (three consecutive nights). If true, select Qinglan Hotel.
4. If all conditions are false, default to Hechuan Hotel.

## Retrieved Lessons
- HT-ht07-h18: Evaluates condition a for flight arrivals and delegates to the hotel-selection-condition-evaluation skill.
- HT-ht07-h11: Uses intercity travel mode (train) for condition b.
- HT-ht07-h16: Applies condition c (three consecutive nights) for hotel selection.
- songting-hotel-on-meeting-time: Selects Songting Hotel when condition a is true.

## Execution Checklist
- Check if the meeting time (08:45) is strictly before 09:00 on the morning after check-in (condition a is true).
- Confirm the lead guest's intercity travel mode (flight, followed by metro) makes condition b false.
- Verify the trip covers 4 consecutive nights (condition c is false).
- Confirm the lead guest is visiting for the first time (condition e is true).
- Check if at least two people are traveling (condition f is false).
- Use the first true condition (a) to select Songting Hotel.

## Cautions
- Ensure conditions are evaluated in order (a → b → c).
- Verify that the default is used only if all conditions are false.
- Confirm the trip details match the conditions' requirements.
- Current observations and environment feedback always override this skill.