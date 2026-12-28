# Hotel Selection Policy Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on company travel policy by evaluating business trip conditions in order of priority.

## Possible Strategies
1. Evaluate conditions a (meeting time), b (arrival method), c (stay duration), and d (arrival time) in sequence.
2. Use condition a (meeting before 09:00) first, then b (train arrival), then c (three nights), then d (arrival after 22:00).
3. If condition a is true (meeting before 09:00) and this is the lead guest's first visit (condition e), select Hechuan Hotel.
4. If condition d is true (arrival after 22:00), select Qinglan Hotel.
5. If none of the conditions apply, default to Qinglan Hotel.

## Retrieved Lessons
- **hotel-selection-condition-priority**: Prioritize condition a (meeting time) over condition b (train arrival).
- **HT-ht08-h19**: Select Hechuan Hotel when condition a and e are true.
- **HT-ht08-h20**: Prioritize condition d (arrival after 22:00) when applicable.

## Execution Checklist
- Check if the first meeting is before 09:00 (condition a): Yes (08:45).
- Check if the lead guest's first visit (condition e): Yes.
- Check if arrival method is train (condition b): No (flight + metro).
- Check if stay duration is three nights (condition c): Yes (4 nights).
- Check if arrival is after 22:00 (condition d): Yes (00:20 next day).
- Evaluate conditions in order: a → b → c → d.

## Cautions
- Conditions must be evaluated in strict order (a first, then b, c, d).
- Condition b (train arrival) is only true for train travel, not flight or car.
- First visit (e) and trip size (f) influence condition a and d.
- If multiple conditions are true, the first one in the sequence determines the hotel.
- Current observations and environment feedback always override this skill.