# Hotel Selection for Business Trips

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel from four options based on the company's travel policy, evaluating conditions in a specific order and using a default when no conditions apply.

## Possible Strategies
Evaluate conditions a (early meeting), b (train arrival), and c (three+ nights) in order. Select the hotel mapped to the first true condition. If all are false, use the default Qinglan Hotel.

## Retrieved Lessons
- HT-ht07-h05: Songting Hotel is selected when condition a (early meeting) is true.
- HT-ht07-h15: Yunbo Hotel is selected when condition c (three+ nights) is true.
- HT-ht07-h16: Qinglan Hotel is selected when condition c (three+ nights) is true (conflicting with HT-ht07-h15).
- HT-ht07-h08: Songting Hotel is selected when condition a is true, with Qinglan as fallback if a, b, c are all false.

## Execution Checklist
1. **Check condition a**: Is the first meeting on the day after check-in strictly before 09:00?  
   - In this case: Meeting starts at 09:10 → **a is false**.
2. **Check condition b**: Is the lead guest's final intercity leg a train?  
   - In this case: Arrival by intercity train → **b is true**.
3. **Map condition b to hotel**: If true, select **Yunbo Hotel** (based on condition b's relevance to train arrival).
4. **If all conditions a, b, c are false**, use **Qinglan Hotel** as the default.

## Cautions
- Conflicting retrieved skills for condition c (Yunbo vs. Qinglan). Prioritize condition b (train arrival) over c in this case.
- Ensure condition evaluation order: a → b → c.
- Verify that the lead guest's arrival method (train) and meeting time (after 09:00) are correctly interpreted.

Current observations and environment feedback always override this skill.