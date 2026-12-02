# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the contract hotel based on the first true condition among a (meeting before 09:00), b (train arrival), and c (3 consecutive nights), or use the default if none are true.

## Possible Strategies
1. Evaluate conditions in order: a → b → c. Use the first true condition's hotel; default if none are true.
2. Leverage retrieved skills for specific conditions:
   - If condition a is true, select Songting Hotel (HT-ht02-h01).
   - If condition b is true (train arrival), select Hechuan Hotel (HT-ht02-h14).
   - If condition c is true (3 consecutive nights), select Hechuan Hotel (HT-ht02-h18).

## Retrieved Lessons
- HT-ht02-h01: Songting Hotel for condition a (meeting before 09:00).
- HT-ht02-h14: Hechuan Hotel for condition b (train arrival).
- HT-ht02-h18: Hechuan Hotel for condition c (3 consecutive nights).

## Execution Checklist
1. **Check condition a**: Meeting starts strictly before 09:00 on the morning after check-in.  
   - In this case, the meeting starts at 09:00, so **a is false**.
2. **Check condition b**: Lead guest arrives by train.  
   - The lead guest arrives by coach (bus), so **b is false**.
3. **Check condition c**: Booking covers at least three consecutive nights.  
   - The booking is for 3 nights, so **c is true**.
4. **Apply condition c**: Select Hechuan Hotel as the contract hotel.

## Cautions
- Ensure conditions are evaluated in order (a → b → c). 
- Default applies only when a, b, c are all false. 
- If condition d (arrival time) or e (first visit) are true, they are not part of the initial three conditions and do not override the first true condition among a, b, c.
- Always verify the meeting time, arrival method, and booking duration against the task_instruction.