# Hotel Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on trip conditions and company policy when evaluating three criteria (a, b, c) and a default option.

## Possible Strategies
1. **Evaluate condition a** (meeting before 09:00 on day after check-in) first. If true, select **Qinglan Hotel** (supported by historical data where `a` was true and the correct label was Qinglan Hotel). 
2. **Check condition b** (train arrival) if `a` is false. If true, select **Yunbo Hotel** (confirmed when `b` was true and arrival was by train). 
3. **Assess condition c** (multi-night stay) if previous conditions are false. If true, select **Hechuan Hotel** (linked to `c` in some historical cases). 
4. **Use default** (no clear conditions) if all three are false. 

## Retrieved Lessons
- **Condition a** (meeting before 09:00) maps to **Qinglan Hotel** in multiple historical cases (HT-ht05-h02, HT-ht05-h20). 
- **Condition b** (train arrival) maps to **Yunbo Hotel** (HT-ht05-h16) or **Hechuan Hotel** (HT-ht05-h05), but **Yunbo Hotel** is prioritized when `b` is true. 
- **Condition c** (multi-night stay) is not applicable here (trip covers one night). 

## Execution Checklist
1. **Check arrival time**: 20:40 on check-in date → **d = false** (before 22:00 cutoff). 
2. **Verify meeting time**: 08:45 on day after check-in → **a = true** (strictly before 09:00). 
3. **Confirm intercity leg**: Flight followed by metro → **b = false** (flight is not a train). 
4. **Check first visit**: Lead guest has visited before → **e = false**. 
5. **Traveler count**: Only lead guest → **f = false**. 

Since **a = true**, prioritize **Qinglan Hotel** as the first applicable condition. 

## Cautions
- Conflicting historical data exists for `a` (some suggest Qinglan Hotel, others Hechuan Hotel). Resolve by prioritizing the first true condition. 
- **b = false** because the final intercity leg is a flight, not a train. 
- **c = false** as the trip covers only one night. 

Current observations and environment feedback always override this skill.