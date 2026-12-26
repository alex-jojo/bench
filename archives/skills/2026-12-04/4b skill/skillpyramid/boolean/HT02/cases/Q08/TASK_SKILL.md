# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the contract hotel based on the company's travel policy by evaluating conditions related to arrival time, meeting schedules, and trip details.

## Possible Strategies
Evaluate conditions in order (a, b, c) and use the first true condition. If all three are false, apply the default based on remaining factors (d, e, f).

## Retrieved Lessons
- HT-ht02-h01: Songting Hotel for meeting before 09:00.
- HT-ht02-h14: Hechuan Hotel for train arrival.
- HT-ht02-h18: Condition-based selection (e.g., three consecutive nights).

## Execution Checklist
1. **Check Meeting Time (Condition a):**  
   - Meeting starts strictly before 09:00 on the morning after check-in.  
   - **False** (meeting starts at 09:10, which is after 09:00).

2. **Check Intercity Transport (Condition b):**  
   - Final intercity leg is a train.  
   - **False** (arrival by car).

3. **Check Stay Duration (Condition c):**  
   - Booking covers at least three consecutive nights.  
   - **False** (2 consecutive nights).

4. **Check Arrival Time (Condition d):**  
   - Arrival at or after 22:00 on the check-in date.  
   - **True** (arrival at 23:10).

5. **Check First Visit (Condition e):**  
   - Lead guest's first visit to the destination city.  
   - **True** (first visit).

6. **Check Trip Size (Condition f):**  
   - At least two people on the trip.  
   - **False** (lead guest alone).

**First True Condition:** Condition d (arrival after 22:00) is true.  
**Default Logic:** Since conditions a, b, c are false, default is applied based on d, e, f.

## Cautions
- Conditions are evaluated in strict order (a → b → c → d → e → f).
- Default logic may require additional factors not explicitly defined in the problem.
- Ensure the lead guest's first visit (e) and arrival time (d) are prioritized when conditions are false.

Current observations and environment feedback always override this skill.