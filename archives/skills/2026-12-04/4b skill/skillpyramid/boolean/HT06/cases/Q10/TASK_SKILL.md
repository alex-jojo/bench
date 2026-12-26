# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel for a business trip based on the company's travel policy, evaluating conditions related to meeting times, arrival methods, group size, and first visits.

## Possible Strategies
Evaluate the six conditions in order (a, b, c, d, e, f). The first true condition determines the hotel. If no condition is true, use the default. The lead guest's travel mode (train), arrival time, and meeting schedule are critical factors.

## Retrieved Lessons
- **Condition b (train arrival):** When the lead guest arrives by train, the hotel is **Yunbo Hotel** (HT-ht06-h04, HT-ht06-h11).
- **Condition a (meeting before 09:00):** If the meeting starts before 09:00, the hotel is **Yunbo Hotel** (HT-ht06-h05).
- **Condition d (arrival after 22:00):** If the lead guest arrives after 22:00, the hotel is determined by first visit status (e) or group size (f) (HT-ht06-h16).

## Execution Checklist
1. **Check condition a:** Is the meeting strictly before 09:00 on the morning after check-in?  
   - Meeting at 09:10 → **False**.
2. **Check condition b:** Is the lead guest arriving by train?  
   - Arrival by train → **True**.  
   - **Hotel: Yunbo Hotel** (per HT-ht06-h04 and HT-ht06-h11).
3. **Check condition c:** Does the booking cover at least three consecutive nights?  
   - 5 consecutive nights → **True**, but not the first true condition.
4. **Check condition d:** Is the arrival at or after 22:00?  
   - Arrival at 21:15 → **False**.
5. **Check condition e:** Is this the lead guest's first visit?  
   - First visit → **True**, but not the first true condition.
6. **Check condition f:** Are at least two people on the trip?  
   - Traveling alone → **False**.

## Cautions
- Conditions must be evaluated in strict order.  
- Train arrival (b) takes precedence over other conditions.  
- Arrival time (21:15) and meeting schedule (09:10) directly affect condition a and d.  
- If the first true condition is b (train), the hotel is **Yunbo Hotel**.  
- If the first true condition is d (arrival after 22:00), the hotel is determined by first visit (e) or group size (f).  

Current observations and environment feedback always override this skill.