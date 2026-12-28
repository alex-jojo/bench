# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the first true condition (a, b, c, d, e, f) with train arrival (b) overriding other conditions.

## Possible Strategies
Evaluate conditions a (meeting time), b (arrival mode), and c (booking duration) in order. If any is true, apply the corresponding hotel selection. If all are false, use the default.

## Retrieved Lessons
- HT-ht09-h19: Select Yunbo Hotel for 3-night stays when train arrival (b) is false.
- HT-ht09-h01: Select Hechuan Hotel for train arrivals (b is true).
- HT-ht09-h05: Select Songting Hotel for arrivals after 22:00 (d is true).
- HT-ht09-h18: Select Hechuan Hotel for 3-night stays when train arrival (b) is false.

## Execution Checklist
1. Check if condition **a** is true (meeting starts before 09:00 on the day after check-in).  
   - The lead guest's meeting starts at 08:59, so **a is true**.  
   - Select **Yunbo Hotel** as per the first true condition.  

2. If **a** is false, check if condition **b** (train arrival) is true.  
   - The lead guest arrives by coach, so **b is false**.  

3. If **b** is false, check if condition **c** (3 consecutive nights) is true.  
   - The booking covers 3 nights, so **c is true**.  
   - Since **b is false**, select **Yunbo Hotel** as per HT-ht09-h19.  

4. If all conditions are false, default to **Qinglan Hotel**.  

## Cautions
- Ensure conditions are evaluated in strict order (a → b → c).  
- Verify that all facts are applied exactly once across the conditions.  
- The lead guest's first visit (e) and trip size (f) are not part of the first three conditions but may influence other rules.  
- Current observations and environment feedback always override this skill.