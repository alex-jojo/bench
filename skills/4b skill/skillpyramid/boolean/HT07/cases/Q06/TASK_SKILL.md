# Hotel Selection Based on Travel Policy Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel for a business trip based on the lead guest's travel details, meeting time, and arrival conditions.

## Possible Strategies
1. Check conditions a (meeting time), b (transport mode), c (stay duration), d (arrival time), e (first visit), and f (group size) in order.
2. Use the first true condition to determine the hotel.
3. If no conditions are true, default to "Qinglan Hotel".

## Retrieved Lessons
- HT-ht07-h06: Train arrival (condition b) → "Songting Hotel"
- HT-ht07-h07: First visit (condition e) → "Yunbo Hotel"
- HT-ht07-h11: Meeting time (condition a) → "Songting Hotel"

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 on the day after check-in.  
   - Meeting at 14:00 → **False**.
2. **Check condition b**: Final intercity leg is a train.  
   - High-speed train → **True**. Use "Songting Hotel".
3. **Check condition c**: At least three nights.  
   - One-night trip → **False**.
4. **Check condition d**: Arrival after 22:00.  
   - Arrival at 00:20 → **True**, but condition b is already true.
5. **Check condition e**: First visit.  
   - Lead guest has visited before → **False**.
6. **Check condition f**: At least two people.  
   - Only lead guest → **False**.

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f).
- Conflicting facts (e.g., first visit vs. train arrival) are resolved by the first true condition.
- Always prioritize condition b (train) over other conditions when applicable.
- If no conditions are true, default to "Qinglan Hotel".

Current observations and environment feedback always override this skill.