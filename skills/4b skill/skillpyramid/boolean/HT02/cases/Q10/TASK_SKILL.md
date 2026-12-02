# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the contract hotel based on the first true condition (a, b, c) or the default, following the company's travel policy.

## Possible Strategies
Evaluate conditions a (meeting time), b (train arrival), and c (stay duration) in order. Use the first true condition; otherwise, apply the default.

## Retrieved Lessons
- HT-ht02-h01: Select Songting Hotel when condition a (meeting before 09:00) is true.
- HT-ht02-h14: Select Hechuan Hotel when condition b (train arrival) is true.
- HT-ht02-h18: Select Qinglan Hotel when condition c (three nights) is true.

## Execution Checklist
1. **Check condition a**: Meeting starts strictly before 09:00 on the morning after check-in.
   - In this case, the meeting is at 08:45, so **condition a is true**.
   - Use **Songting Hotel** as per HT-ht02-h01.
2. **Check condition b**: Final intercity leg is a train.
   - The lead guest's route is a flight, so **condition b is false**.
3. **Check condition c**: Booking covers at least three consecutive nights.
   - The request covers one night, so **condition c is false**.
4. **Default**: If all conditions are false, use the default (Qinglan Hotel).

## Cautions
- Conditions are evaluated in strict order (a → b → c).
- Prioritize condition a over b/c.
- Default applies only if all conditions fail.
- Ensure the meeting time is strictly before 09:00 (not 09:00 or later).
- Verify the lead guest's travel mode (flight, train, etc.) and stay duration.

Current observations and environment feedback always override this skill.