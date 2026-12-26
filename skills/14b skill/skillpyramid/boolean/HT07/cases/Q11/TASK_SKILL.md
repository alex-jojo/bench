# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel from four options based on a company's travel policy, which evaluates conditions a-f in sequence.

## Possible Strategies
Evaluate conditions in the specified order (a → b → c → d → e → f). The first true condition determines the hotel selection. If all are false, default to Qinglan Hotel.

## Retrieved Lessons
- **HT-ht07-h19**: Select Hechuan Hotel when conditions a (early meeting), b (train arrival), and d (late arrival) are all true.
- **HT-ht07-h10**: Select Hechuan Hotel when conditions c (three+ nights) and d (late arrival) are true.
- **HT-ht07-h11**: Select Qinglan Hotel when conditions d (late arrival), c (three+ nights), and f (solo travel) are true, with fallback logic.

## Execution Checklist
1. **Check condition a**: Is the meeting strictly before 09:00 on the morning after check-in?  
   - *In this case*: Yes (08:45 is true).  
   - *If true*: Select **Songting Hotel** (as per HT-ht07-h14).

2. **If a is false**, check condition b: Is the final intercity leg a train?  
   - *In this case*: No (flight + metro; b = false).

3. **If b is false**, check condition c: Are three+ consecutive nights booked?  
   - *In this case*: Yes (4 nights; c = true).

4. **If c is false**, check condition d: Is arrival at or after 22:00 on check-in date?  
   - *In this case*: Yes (00:20 next day; d = true).

5. **If d is false**, check condition e: Is this the lead guest's first visit?  
   - *In this case*: Yes (e = true).

6. **If e is false**, check condition f: Are at least two people traveling?  
   - *In this case*: No (only lead guest; f = false).

7. **If all conditions are false**, default to **Qinglan Hotel**.

## Cautions
- Strictly follow the evaluation order (a → b → c → d → e → f).
- Default to Qinglan Hotel **only** when all six conditions are explicitly false.
- Arrival times must be interpreted in **local time** (as specified in the task).
- Do not assume condition precedence; rely on the explicit evaluation order.

Current observations and environment feedback always override this skill.