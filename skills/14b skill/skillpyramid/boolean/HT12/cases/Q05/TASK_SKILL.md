# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel for a business trip based on the company's travel policy, evaluating conditions related to check-in timing, first-time visits, and travel method.

## Possible Strategies
Evaluate conditions a (early meeting), c (three-night stay), and e (first visit) in sequence. The first true condition determines the hotel selection via shared evaluation logic. If all are false, use the default.

## Retrieved Lessons
- HT-ht12-h14: Maps 3-night stays (c), late arrivals (d), and first visits (e) to hotels via shared logic.
- HT-ht12-h18: Selects Qinglan Hotel when the first true condition is a, c, or d.
- HT-ht12-h10: Excludes Hechuan Hotel when condition a is true.

## Execution Checklist
1. **Check condition a**: Is the meeting strictly before 09:00 on the morning after check-in?  
   - In this case, the meeting starts at 09:30 → **a = false**.

2. **Check condition c**: Does the booking cover at least three consecutive nights?  
   - Yes, the stay is for 3 consecutive nights → **c = true**.

3. **Check condition e**: Is this the lead guest's first visit to the destination?  
   - Yes → **e = true**.

4. **Evaluate conditions in order**:  
   - The first true condition is **c** (3-night stay).  
   - According to HT-ht12-h18, when the first true condition is **c**, **Qinglan Hotel** is selected.

5. **Final Decision**:  
   - Select **Qinglan Hotel** based on condition **c** being true.

## Cautions
- Ensure conditions are evaluated in strict order (a → c → e).
- Arrival time interpretation depends on check-in date boundaries (e.g., 19:30 is before 22:00 → **d = false**).
- Do not assume Qinglan Hotel is correct unless condition **c**, **a**, or **d** is the first true condition.
- Hechuan Hotel is excluded if condition **a** is true (not applicable here).

Current observations and environment feedback always override this skill.