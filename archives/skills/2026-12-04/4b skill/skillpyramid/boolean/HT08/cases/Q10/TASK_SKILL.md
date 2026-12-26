# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy, evaluating conditions related to arrival time, transportation mode, group size, and first-time visits.

## Possible Strategies
Evaluate the three conditions (a, b, c) in order. If none are true, apply the default rule based on first-time visit status and group size.

## Retrieved Lessons
- HT-ht08-h18: When the default condition (d) is true (arrival at or after 22:00 on check-in date), the hotel is selected based on the lead guest's first visit status (e) and group size (f).
- HT-ht08-h10: Select Hechuan Hotel when the lead guest is visiting for the first time (e = true) and arrives at or after 22:00 (d = true), after confirming train arrival (b) does not override this rule.
- train-arrival-to-yunbo-hotel: Select Yunbo Hotel specifically when the lead guest arrives by train (condition b is true).

## Execution Checklist
1. **Check arrival time**: The hotel arrival is expected at 20:40 on the scheduled check-in date. This is before 22:00, so condition d is false.
2. **Determine transportation mode**: The lead guest's route is a flight into the city, followed by the metro. The final intercity leg is a flight, so condition b is false.
3. **Verify group size**: The party has 3 travelers, including the lead guest. Condition f is true.
4. **Assess first-time visit**: The lead guest is visiting the city for the first time. Condition e is true.
5. **Evaluate conditions in order**: 
   - Condition a (meeting before 09:00) is false.
   - Condition b (train arrival) is false.
   - Condition c (three consecutive nights) is false.
6. **Apply default rule**: Since all three conditions (a, b, c) are false, the default is applied. The default is based on condition e (first-time visit) and f (group size). With e and f both true, Hechuan Hotel is selected.

## Cautions
- Ensure conditions are evaluated in order, and the default logic is applied only when all conditions are false.
- The default rule is not explicitly defined in the task structure but is inferred from the combination of first-time visit status and group size.
- The final hotel selection is determined by the first true condition among a, b, c, or the default rule.