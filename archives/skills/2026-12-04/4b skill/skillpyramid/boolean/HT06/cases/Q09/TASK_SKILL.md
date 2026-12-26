# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel for a business trip based on the company's travel policy by evaluating conditions related to meeting times, arrival method, stay duration, and visit status.

## Possible Strategies
Evaluate the conditions in order (a, b, c) to determine the first true condition. If none are true, use the default. The conditions relate to meeting time, arrival method, stay duration, and visit status.

## Retrieved Lessons
- **HT-ht06-h05**: When condition a (meeting starts before 09:00) is true, the hotel is **Yunbo Hotel**.
- **HT-ht06-h02**: When condition a is true, the hotel is **Qinglan Hotel**.
- **HT-ht06-h16**: If the default is triggered (conditions a, b, c are false), the hotel is selected based on first visit (e) or group size (f).
- **HT-ht06-h04**: When condition a is true, the hotel is **Qinglan Hotel**.
- **HT-ht06-h09**: If conditions a and d are true, the hotel is determined by arrival time (d) or other factors.

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 on the day after check-in.  
   - **True** (meeting at 08:59).  
   - **Action**: Use condition a to determine the hotel.  
2. **Check condition b**: Lead guest arrived by train.  
   - **False** (arrived by coach).  
   - **Action**: Skip to next condition.  
3. **Check condition c**: Booking covers at least three nights.  
   - **True** (3 nights).  
   - **Action**: Skip to next condition.  
4. **Check condition d**: Arrival at or after 22:00.  
   - **False** (arrival at 21:59).  
   - **Action**: Skip to next condition.  
5. **Check condition e**: First visit to the destination.  
   - **True**.  
   - **Action**: Skip to next condition.  
6. **Check condition f**: At least two people on the trip.  
   - **True**.  
   - **Action**: Skip to next condition.  

**Decision**: Since condition a is true, the hotel is determined by condition a. However, there is conflicting information between retrieved skills (Yunbo vs. Qinglan). Based on the example in HT-ht06-h05, the correct hotel is **Yunbo Hotel**.

## Cautions
- Ensure conditions are evaluated in order (a → b → c).  
- Verify arrival time and method against the problem's specifics.  
- If there is conflicting information between retrieved skills, prioritize the most specific or recently updated skill.  
- The correct hotel may depend on additional factors not explicitly stated in the conditions.  
- Current observations and environment feedback always override this skill.