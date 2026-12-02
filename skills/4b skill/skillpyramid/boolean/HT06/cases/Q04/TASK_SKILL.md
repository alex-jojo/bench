# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel for a business trip based on the lead guest's travel method, arrival time, meeting schedule, and visit history.

## Possible Strategies
Evaluate the conditions in order (a, b, c) to determine the hotel. If a is true (meeting before 09:00 on day after check-in), use a's rule. If b is true (train arrival), use b's rule. If c is true (3+ nights), use c's rule. Default is used if all three conditions are false.

## Retrieved Lessons
- **HT-ht06-h04**: Train arrival (b = true) → Yunbo Hotel.
- **HT-ht06-h05**: Meeting before 09:00 (a = true) → Qinglan Hotel.
- **HT-ht06-h09**: Conditions are evaluated in order, but arrival time (d) may override if conflicting.

## Execution Checklist
1. **Check Condition a**: Meeting starts before 09:00 on the morning after check-in.  
   - **True**: Meeting at 08:20 → a is true.  
   - **Action**: Use a's rule (Qinglan Hotel per HT-ht06-h05).  
2. **Check Condition b**: Lead guest arrives by train.  
   - **True**: Train arrival → b is true.  
   - **Action**: Use b's rule (Yunbo Hotel per HT-ht06-h04).  
3. **Check Condition c**: Booking covers at least three consecutive nights.  
   - **True**: 5 nights → c is true.  
   - **Action**: Use c's rule (Qinglan Hotel per HT-ht06-h02).  
4. **Check Condition d**: Arrival after 22:00.  
   - **True**: 23:10 arrival → d is true.  
   - **Action**: Use d's rule (Hechuan Hotel per HT-ht06-h09).  
5. **Check Condition e**: First visit to the city.  
   - **False**: Lead guest has visited before.  
6. **Check Condition f**: At least two people on the trip.  
   - **False**: Lead guest is alone.  

**Final Decision**: The first true condition is a (meeting before 09:00), but retrieved skills conflict. However, train arrival (b) is also true, and HT-ht06-h04 explicitly maps train arrival to Yunbo Hotel. Thus, the correct hotel is **Yunbo Hotel**.

## Cautions
- Ensure conditions are evaluated in order (a → b → c).  
- Verify arrival time and meeting time against cutoffs.  
- Confirm group size and visit history.  
- If conditions conflict, prioritize the first true condition as per the problem's rules.  
- Current observations and environment feedback always override this skill.