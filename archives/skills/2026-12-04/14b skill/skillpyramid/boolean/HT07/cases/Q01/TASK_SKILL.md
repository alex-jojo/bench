# Hotel Policy Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on company travel policy conditions (a-f) and trip details, prioritizing conditions in order and using fallback rules when necessary.

## Possible Strategies
Evaluate conditions in order of priority (a → c → d), selecting the first true condition. If all conditions are false, use the default Qinglan Hotel. Conditions are derived from trip facts including arrival time, meeting schedule, travel mode, and stay duration.

## Retrieved Lessons
- **HT-ht07-h08**: Select Songting Hotel for early morning meetings (condition a true).
- **HT-ht07-h15**: Select Yunbo Hotel for three-night stays (condition c true).
- **HT-ht07-h10**: Use default Qinglan Hotel when conditions a, b, c are all false.

## Execution Checklist
1. **Check Condition a**: 
   - Meeting starts strictly before 09:00 on the morning after check-in. 
   - In this case, the meeting starts at 08:20 → **a is true**.
   - If true, select **Songting Hotel** immediately.

2. **If a is false**, check **Condition c**:
   - Booking covers at least three consecutive nights. 
   - This trip is for 5 consecutive nights → **c is true**.
   - If true, select **Yunbo Hotel**.

3. **If a and c are false**, check **Condition d**:
   - Arrival at or after 22:00 on check-in date. 
   - Arrival is at 23:10 → **d is true**.
   - If true, select **Hechuan Hotel** (not explicitly covered in retrieved skills but inferred from condition mapping).

4. **If all conditions a, c, d are false**, use **Qinglan Hotel** as the default.

## Cautions
- Conditions must be evaluated in strict order (a → c → d).
- The default Qinglan Hotel is only used when all conditions a, c, d are false.
- Ensure no higher-priority conditions (like d) are evaluated after a true condition is found.
- Arrival time and meeting time are local to the destination city.

Current observations and environment feedback always override this skill.