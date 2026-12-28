# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the lead guest's intercity travel mode, meeting time, and trip details.

## Possible Strategies
1. Evaluate conditions a, b, c, d, e, f in order. The first true condition dictates the hotel choice; otherwise, the default is used.
2. If condition a (meeting before 09:00) is true, select Songting Hotel.
3. If condition b (train arrival) is true, use shared condition evaluation logic.
4. If condition c (three-night stay) is true, apply three-night stay rules.
5. If condition d (arrival after 22:00) is true, prioritize arrival timing.
6. If condition e (first visit) is true, consider first-time visit rules.
7. If condition f (group size) is true, account for multiple travelers.

## Retrieved Lessons
- HT-ht07-h11: Use Songting Hotel when condition a (meeting before 09:00) is true.
- HT-ht07-h13: Prioritize condition a if meeting time meets criteria.
- songting-hotel-on-meeting-time: Directly map condition a to Songting Hotel.

## Execution Checklist
- Check if meeting starts before 09:00 (condition a): Yes (08:59).
- Confirm intercity travel mode (coach): Condition b is false.
- Verify stay duration (3 nights): Condition c is true.
- Validate arrival time (21:59): Condition d is false.
- Confirm first visit (e): True.
- Check group size (2 travelers): Condition f is true.

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f).
- Prioritize condition a if meeting time meets criteria.
- Ensure no higher-priority conditions override the first true condition.
- Use "Qinglan Hotel" only if all conditions are false.

Current observations and environment feedback always override this skill.