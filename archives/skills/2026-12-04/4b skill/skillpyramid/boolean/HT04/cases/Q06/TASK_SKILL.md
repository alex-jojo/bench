# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel based on the company's travel policy conditions related to meeting times, transportation, stay duration, and first-time visits.

## Possible Strategies
Evaluate the three conditions in order (a, b, c) and apply the first true condition. If none are true, use the default. Conditions relate to meeting time, transportation type, stay duration, and first-time visit.

## Retrieved Lessons
- **HT-ht04-h06**: When condition a (meeting before 09:00) is true, the required hotel is **Hechuan Hotel**.
- **HT-ht04-h16**: When condition a is true, the required hotel is **Songting Hotel**.
- **HT-ht04-h15**: When condition a is true, **Songting Hotel** is the required hotel.
- **HT-ht04-h05**: If the lead guest arrives by train (b = true) and the arrival time is after 22:00 (d = true), the default condition applies, selecting **Yunbo Hotel**.

## Execution Checklist
1. **Check Condition a**: Meeting starts strictly before 09:00 on the day after check-in.  
   - **False** (meeting at 09:30, which is after 09:00).  
2. **Check Condition b**: Lead guest arrives by train.  
   - **False** (flight arrival).  
3. **Check Condition c**: Booking covers at least three consecutive nights.  
   - **True** (3-night stay).  
   - **Apply Condition c**: Use the hotel associated with a 3-night stay.  
4. **Check Default**: If all conditions are false, use the default.  
   - **Not applicable** (Condition c is true).  

## Cautions
- Ensure conditions are evaluated in strict order (a → b → c).  
- Verify that all facts (e.g., first-time visit, transportation type) are correctly applied.  
- If the first true condition is c, the hotel selection depends on the mapping of "three consecutive nights" to a specific hotel, which is not explicitly defined in the provided examples.  
- The default (e.g., **Qinglan Hotel**) is only used if all three conditions are false.  

Current observations and environment feedback always override this skill.