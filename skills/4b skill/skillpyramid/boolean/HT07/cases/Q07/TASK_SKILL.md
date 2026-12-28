# Hotel Selection Based on Train Arrival and Meeting Time

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the lead guest's intercity travel mode (train) and meeting time, following the company's travel policy.

## Possible Strategies
1. Check if the lead guest's final intercity leg is a train (condition b). If true, apply the train-specific rule.
2. Evaluate the meeting time (condition a) to determine if it falls before 09:00 on the day after check-in.
3. Confirm the stay duration (condition c) and arrival timing (condition d) to ensure they meet the criteria.
4. Verify if this is the lead guest's first visit (condition e) and group size (condition f).

## Retrieved Lessons
- **HT-ht07-h06**: If condition b (train arrival) is true, select Songting Hotel.
- **HT-ht07-h13**: If condition a (meeting before 09:00) is true, select Songting Hotel.
- **HT-ht07-h16**: If condition c (three consecutive nights) is true, select Hechuan Hotel if applicable.

## Execution Checklist
1. **Check intercity travel mode**: The lead guest arrives by train (condition b is true).
2. **Check meeting time**: The meeting starts at 09:10, which is after 09:00, so condition a is false.
3. **Check stay duration**: The lead guest is traveling for 5 consecutive nights (condition c is true).
4. **Check arrival timing**: The lead guest arrives at 23:10, which is after 22:00, so condition d is true.
5. **Check first visit**: The lead guest is visiting the city for the first time (condition e is true).
6. **Check group size**: The lead guest is traveling alone (condition f is false).

## Cautions
- Ensure the train arrival (condition b) is the first true condition and not overridden by other rules.
- Confirm the meeting time is strictly before 09:00 if condition a is true.
- Validate that the stay duration (condition c) and arrival timing (condition d) meet the criteria.
- Avoid conflicting conditions (e.g., condition e and f) that might override the train-specific rule.

Current observations and environment feedback always override this skill.