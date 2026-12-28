# Hotel Booking Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel based on the company's travel policy by evaluating conditions related to arrival time, meeting schedules, and trip details.

## Possible Strategies
1. Evaluate the lead guest's arrival time against the 22:00 cutoff on the check-in date (condition d).
2. Check if the lead guest's first visit to the destination city (condition e) applies.
3. Consider the number of people traveling (condition f).
4. Use the first true condition to select the hotel; if none are true, default to the appropriate option.

## Retrieved Lessons
- If the lead guest arrives after 22:00 on the check-in date, condition d is true.
- If the lead guest is visiting the city for the first time, condition e is true.
- If only one person is traveling, condition f is false.
- The correct hotel is determined by the first true condition among a, b, c, d, e, f.

## Execution Checklist
1. Check if the arrival time is at or after 22:00 on the check-in date (condition d). If true, select the hotel based on this condition.
2. If condition d is false, check if the lead guest is visiting the city for the first time (condition e). If true, select the hotel based on this condition.
3. If conditions d and e are false, check if the trip covers at least three consecutive nights (condition c). If true, select the hotel based on this condition.
4. If conditions d, e, and c are false, check if the lead guest is traveling with at least two people (condition f). If true, select the hotel based on this condition.
5. If all conditions are false, use the default hotel option.

## Cautions
- Ensure the arrival time is correctly compared to the 22:00 cutoff.
- Verify that the lead guest's visit status (first time or not) is accurately determined.
- Confirm the number of travelers to apply condition f correctly.
- Always prioritize the first true condition in the evaluation order.
- Current observations and environment feedback always override this skill.