# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy by evaluating conditions related to arrival time, transportation mode, and trip duration.

## Possible Strategies
Evaluate the conditions in order (a, b, c, d, e, f) and apply the first true condition. If none are true, use the default. The decision is based on the lead guest's itinerary and company policy.

## Retrieved Lessons
- HT-ht09-h01: Train arrival → Hechuan Hotel
- HT-ht09-h18: Three consecutive nights → Hechuan Hotel
- HT-ht09-h06: First true condition rule

## Execution Checklist
1. **Check arrival time**: The lead guest arrives at 19:30 on the check-in date (condition d is false).
2. **Check transportation mode**: The lead guest travels by flight (condition b is false).
3. **Check trip duration**: The stay is for 3 consecutive nights (condition c is true).
4. **Check first visit**: The lead guest is visiting the city for the first time (condition e is true).
5. **Check minimum guests**: Only the lead guest is traveling (condition f is false).

## Cautions
- Ensure all conditions are evaluated in order.
- Verify that the lead guest's itinerary meets the criteria for each condition.
- If condition c is true, select Hechuan Hotel as per HT-ht09-h18.
- If condition b is true, delegate to the train-specific hotel selection (HT-ht09-h01).
- If condition a is true, select Yunbo Hotel as per HT-ht09-h06.

Current observations and environment feedback always override this skill.