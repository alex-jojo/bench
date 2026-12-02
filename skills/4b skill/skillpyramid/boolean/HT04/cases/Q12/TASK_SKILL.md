# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel for a business trip based on the company's travel policy, evaluating conditions related to arrival method, meeting times, and stay duration.

## Possible Strategies
Evaluate the three conditions in order (a, b, c). If any condition is true, use the corresponding hotel selection. If all conditions are false, use the default hotel.

## Retrieved Lessons
- HT-ht04-h06: When the first meeting starts strictly before 09:00 on the day after check-in (condition a is true), the required hotel is **Hechuan Hotel**.
- HT-ht04-h15: If the first meeting starts before 09:00 (a is true) and the arrival is after 22:00 (d is true), the hotel is **Songting Hotel**.
- HT-ht04-h05: If the lead guest arrives by train (b is true) and the arrival time is after 22:00 (d is true), the default condition applies, selecting **Yunbo Hotel**.
- HT-ht04-h04: When the lead guest arrives by train (b is true), the hotel is **Yunbo Hotel**.

## Execution Checklist
1. **Check if the meeting starts before 09:00 on the day after check-in (a):**  
   - Meeting starts at 08:30 → **a is true**.  
   - Use the hotel associated with condition a (Hechuan Hotel per HT-ht04-h06).  

2. **Check if the lead guest arrives by train (b):**  
   - Arrival by high-speed train → **b is true**.  
   - However, since condition a is true, this condition is not evaluated.  

3. **Check if the stay covers three nights (c):**  
   - Stay is for one night → **c is false**.  
   - This condition is not evaluated.  

4. **Default (if all conditions are false):**  
   - Not applicable in this case since condition a is true.  

## Cautions
- Ensure the conditions are evaluated in order (a → b → c).  
- Verify that the meeting time, arrival method, and stay duration align with the company's policy.  
- If the first true condition is a (meeting time), prioritize the hotel associated with a.  
- If the first true condition is b (train arrival) or d (arrival after 22:00), follow the corresponding hotel selection.  

Current observations and environment feedback always override this skill.