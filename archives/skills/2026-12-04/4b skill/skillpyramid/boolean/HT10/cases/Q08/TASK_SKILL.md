# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the appropriate hotel based on the company's travel policy, evaluating conditions related to arrival time, transportation mode, and stay duration.

## Possible Strategies
Evaluate the three conditions (a, b, c) in order. If any condition is true, select the hotel based on that condition. If all are false, apply the default policy.

## Retrieved Lessons
- HT-ht10-h13: Default conditions (d, e, f) are used when a, b, c are false.
- HT-ht10-h19: Arrival timing (d) is a key factor when the default is applied.
- HT-ht10-h03: Train arrival (b) overrides other conditions, but this case uses a flight.
- HT-ht10-h09: Meeting time (a) determines the hotel if true.
- HT-ht10-h06: Condition a (meeting time) maps to Songting Hotel, condition b (train) to Yunbo Hotel, and condition c (stay duration) to Hechuan Hotel.

## Execution Checklist
1. **Check condition a**: Meeting starts strictly before 09:00 on the morning after check-in.  
   - **False** (meeting at 09:30).  
2. **Check condition b**: Lead guest arrives by train.  
   - **False** (flight).  
3. **Check condition c**: Booking covers at least three consecutive nights.  
   - **True** (3 nights).  
4. **Apply condition c**: The hotel is determined by the stay duration.  
   - **Hechuan Hotel** is the default for 3-night stays.  
5. **Verify condition d**: Arrival after 22:00 (23:00).  
   - **True**, but condition c takes precedence.  
6. **Check condition e**: First visit to the city.  
   - **True**, but condition c is already applied.  
7. **Check condition f**: At least two people on the trip.  
   - **False** (only the lead guest).  

## Cautions
- Ensure conditions are evaluated in order.  
- Verify that all facts are used exactly once across conditions and the default.  
- If condition c is true, use the hotel associated with the stay duration.  
- If the company's policy for condition c is unclear, prioritize the default (d, e, f) if conditions a, b, c are false.  
Current observations and environment feedback always override this skill.