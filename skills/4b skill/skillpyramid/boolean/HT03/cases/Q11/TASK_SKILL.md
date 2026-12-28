# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel for a business trip based on the company's travel policy by evaluating conditions related to meeting times, transportation, and stay duration.

## Possible Strategies
Evaluate the three conditions in order (a, b, c) to determine the hotel. If none are true, use the default. Conditions include meeting time, transportation type, and stay duration.

## Retrieved Lessons
- HT-ht03-h16: Select Hechuan Hotel when the meeting starts at 08:59 (condition a is true).
- train-arrival-hotel-selection: Select hotel based on train arrival (condition b) when it is the first true condition.
- HT-ht03-h10: Select Songting Hotel when the lead guest arrives by train (condition b) and the arrival is after 22:00 on the check-in date (condition d).

## Execution Checklist
1. Check if condition a (meeting starts before 09:00) is true. If true, select Qinglan Hotel (as per HT-ht03-h07).
2. If condition a is false, check if condition b (train arrival) is true. If true, select Songting Hotel (as per HT-ht03-h10).
3. If condition b is false, check if condition c (three nights) is true. If true, select Hechuan Hotel (as per HT-ht03-h16).
4. If all conditions are false, use the default hotel selection (Songting Hotel).

## Cautions
- Ensure conditions are evaluated in order (a, b, c).
- Verify that all facts are applied correctly as per the task structure.
- Current observations and environment feedback always override this skill.