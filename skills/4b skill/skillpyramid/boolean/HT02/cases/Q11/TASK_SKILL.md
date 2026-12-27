# Hotel Selection Based on Train Arrival

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel based on the lead guest's intercity travel mode and arrival timing, prioritizing the first true condition in the task's evaluation criteria.

## Possible Strategies
Evaluate conditions in order (a, b, c, d, e, f). If condition b (train arrival) is true, select Hechuan Hotel as per the example. Otherwise, use the default.

## Retrieved Lessons
- HT-ht02-h06: Train arrival (b = true) → Hechuan Hotel.
- HT-ht02-h17: Train arrival (b = true) → Hechuan Hotel (not Songting).
- HT-ht02-h01: Meeting time (a = true) → Qinglan Hotel.

## Execution Checklist
1. **Check intercity travel mode**:  
   - If the lead guest's final leg is a **train** (b = true), select **Hechuan Hotel**.  
   - If the lead guest's final leg is a **flight**, **coach**, or **car**, skip this condition.  

2. **Verify arrival timing**:  
   - If arrival is **after 22:00** (d = true), confirm this overrides other conditions only if b is false.  
   - If arrival is **before 22:00** (d = false), this condition is irrelevant unless b is false.  

3. **Check meeting time (a)**:  
   - If the meeting starts **strictly before 09:00** on the day after check-in (a = true), select **Qinglan Hotel**.  
   - If the meeting starts **at or after 09:00** (a = false), skip this condition.  

4. **Confirm other conditions**:  
   - If the stay covers **three consecutive nights** (c = true), this condition is irrelevant unless a, b, or d are false.  
   - If this is the **first visit** (e = true), this condition is irrelevant unless a, b, c, or d are false.  
   - If there are **at least two travelers** (f = true), this condition is irrelevant unless a, b, c, d, or e are false.  

## Cautions
- **Condition priority**: Evaluate conditions in order (a → b → c → d → e → f). The first true condition determines the hotel.  
- **Arrival timing (d)**: Only affects condition d. If b is true, d is irrelevant.  
- **First visit (e)**: Only affects condition e. If b is true, e is irrelevant.  
- **Meeting time (a)**: Only affects condition a. If b is true, a is irrelevant.  
- **Default**: If all conditions are false, select **Songting Hotel**.  

Current observations and environment feedback always override this skill.