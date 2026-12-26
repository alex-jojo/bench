# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel for a business trip based on the company's travel policy, evaluating conditions a→b→c→d→e→f in sequence.

## Possible Strategies
1. Parse trip details to identify relevant facts (a-f)
2. Evaluate conditions in prioritized order (a→b→c→d→e→f)
3. Map the first true condition to the appropriate hotel option

## Retrieved Lessons
- **ht-ht02-h17**: Selects Yunbo Hotel when condition d (arrival at or after 22:00) is the first true condition
- **HT-ht02-h19**: Selects Qinglan Hotel when conditions c (three consecutive nights) and d are true
- **ht-ht02-h03**: Maps hotels to condition combinations like c AND NOT d
- **ht-ht02-h18**: Selects Songting Hotel when condition e (first visit) is the first true condition

## Execution Checklist
1. **Check condition a**: Is the meeting strictly before 09:00 on the morning after check-in? 
   - In this case, the meeting starts at 08:59 → **a is true**
2. **If a is true**, select the hotel mapped to condition a (default if unspecified)
   - No explicit mapping for a in retrieved skills → **default hotel applies**
3. **If a is false**, check condition b: Is the lead guest's final intercity leg a train?
   - Lead guest arrives by intercity coach → **b is false**
4. **If b is false**, check condition c: Is the booking for three consecutive nights?
   - Booking is for 3 nights → **c is true**
5. **If c is true**, select the hotel mapped to condition c (Qinglan Hotel in some cases)
6. **If c is false**, check condition d: Is arrival at or after 22:00?
   - Arrival is at 21:59 → **d is false**
7. **If d is false**, check condition e: Is this the lead guest's first visit?
   - Yes → **e is true**
8. **If e is true**, select Songting Hotel (as per ht-ht02-h18)
9. **If all conditions are false**, use the default hotel

## Cautions
- Ensure conditions are evaluated in strict priority order (a→b→c→d→e→f)
- Correctly interpret arrival time relative to 22:00 cutoff
- Confirm intercity transport type for condition b evaluation
- Default hotel logic may require explicit definition if no condition is true

Current observations and environment feedback always override this skill.