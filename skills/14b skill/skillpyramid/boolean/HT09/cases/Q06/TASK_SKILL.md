# Hotel Selection Based on Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel from [Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel] based on the company's travel policy conditions evaluated in a specific order.

## Possible Strategies
Evaluate conditions in the sequence [a, e AND d, b, c, default] and select the hotel mapped to the first true condition.

## Retrieved Lessons
- HT-ht09-h20: Select Hechuan Hotel when condition d (arrival after 22:00) is the first true condition.
- HT-ht09-h12: Select Yunbo Hotel if train arrival (b) and first visit (e) are both true.
- HT-ht09-h01: Map condition b to Yunbo Hotel when it's the first true condition, regardless of e.

## Execution Checklist
1. Check if condition a is true (meeting starts before 09:00). 
   - If true, select Hechuan Hotel.
2. If a is false, check if e AND d are true (first visit + arrival after 22:00).
   - If true, select Qinglan Hotel (per HT-ht09-h01).
3. If e AND d are false, check if condition b is true (train arrival).
   - If true, select Yunbo Hotel (per HT-ht09-h01).
4. If b is false, check if condition c is true (≥3 nights).
   - If true, select Qinglan Hotel.
5. If all conditions are false, default to Songting Hotel.

## Cautions
- Strictly follow the evaluation order [a, e AND d, b, c, default].
- Arrival time comparisons must use local destination time.
- The default hotel (Songting) is only used when all conditions are false.
- HT-ht09-h12's requirement for both b and e is not strictly enforced here; condition b alone maps to Yunbo Hotel.

Current observations and environment feedback always override this skill.